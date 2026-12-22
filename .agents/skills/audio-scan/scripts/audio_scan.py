#!/usr/bin/env python3
"""audio-scan: split a video's audio into 5-min mono 64k MP3 parts and analyze with Gemini.

Standard library only. Reads GEMINI_API_KEY and WATCH_GEMINI_MODEL from the same
settings the `watch` skill uses (~/.config/watch/.env). Never prints or logs keys.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

API_BASE = 'https://generativelanguage.googleapis.com'
WATCH_CONFIG_FILE = Path.home() / '.config' / 'watch' / '.env'
DEFAULT_GEMINI_MODEL = 'gemini-3.7-flash'
DEFAULT_SEGMENT_SECONDS = 300
DEFAULT_RETRY_WAIT = 60
DEFAULT_MAX_RETRIES = 3


def _is_url(source: str) -> bool:
    return bool(re.match(r'^https?://', source.strip(), re.I))


def _resolve_tool(name: str) -> str:
    home_bin = Path.home() / 'bin' / name
    if home_bin.is_file() and os.access(home_bin, os.X_OK):
        return str(home_bin)
    found = shutil.which(name)
    if found:
        return found
    raise SystemExit(f'Missing required binary: {name}. Expected at ~/bin/{name} or on PATH.')


def _parse_env(text: str) -> dict[str, str]:
    values: dict[str, str] = {}
    for line in text.splitlines():
        raw = line.strip()
        if not raw or raw.startswith('#') or '=' not in raw:
            continue
        key, value = raw.split('=', 1)
        key, value = key.strip(), value.strip()
        if not re.fullmatch(r'[A-Za-z_][A-Za-z_0-9]*', key):
            continue
        if value.startswith(('"', "'")) and len(value) >= 2:
            close = value.find(value[0], 1)
            if close > 0:
                value = value[1:close]
        else:
            value = re.split(r'\s+#', value, maxsplit=1)[0].rstrip()
        values[key] = value
    return values


def _read_env_file(path: Path) -> dict[str, str]:
    try:
        return _parse_env(path.read_text(encoding='utf-8-sig'))
    except FileNotFoundError:
        return {}
    except OSError:
        return {}


def load_gemini_settings(model_override: str | None = None) -> tuple[str, str]:
    user_env = _read_env_file(WATCH_CONFIG_FILE)
    cwd_env = _read_env_file(Path.cwd() / '.env')

    key = (
        os.environ.get('GEMINI_API_KEY', '').strip()
        or user_env.get('GEMINI_API_KEY', '').strip()
        or cwd_env.get('GEMINI_API_KEY', '').strip()
    )
    if not key:
        raise SystemExit(
            f'Missing GEMINI_API_KEY. Set it in {WATCH_CONFIG_FILE} (never commit keys to this repo).'
        )

    model = (
        (model_override or '').strip()
        or os.environ.get('WATCH_GEMINI_MODEL', '').strip()
        or user_env.get('WATCH_GEMINI_MODEL', '').strip()
        or DEFAULT_GEMINI_MODEL
    )
    return key, model


def _scrub(text: str, key: str) -> str:
    if not text:
        return ''
    out = text.replace(key, '[redacted]') if key else text
    return out[:600]


def _slugify(name: str) -> str:
    cleaned = re.sub(r'[^\w\s.-]+', '', name).strip()
    cleaned = re.sub(r'\s+', '_', cleaned)
    return (cleaned or 'video')[:80]


def _fmt_time(seconds: int) -> str:
    seconds = max(0, int(seconds))
    h, rem = divmod(seconds, 3600)
    m, s = divmod(rem, 60)
    return f'{h}:{m:02d}:{s:02d}' if h else f'{m:02d}:{s:02d}'


def _shift_timestamps_in_text(text: str, offset_seconds: int) -> str:
    """Shift part-relative timestamps (MM:SS or H:MM:SS) by offset_seconds when present."""
    if offset_seconds <= 0:
        return text

    def repl(match: re.Match[str]) -> str:
        raw = match.group(1)
        parts = [int(p) for p in raw.split(':')]
        if len(parts) == 2:
            sec = parts[0] * 60 + parts[1]
        else:
            sec = parts[0] * 3600 + parts[1] * 60 + parts[2]
        # Only shift if it looks part-relative (< offset + 360s and < offset)
        if sec < offset_seconds:
            return _fmt_time(sec + offset_seconds)
        return raw

    return re.sub(r'(?<!\d)(\d{1,2}:\d{2}(?::\d{2})?)(?!\d)', repl, text)


def _api_call(method: str, url: str, key: str, *, data=None, headers=None, timeout: float = 120.0):
    req = Request(url, data=data, method=method, headers={'x-goog-api-key': key, **(headers or {})})
    try:
        with urlopen(req, timeout=timeout) as resp:
            return resp.status, dict(resp.headers), resp.read()
    except HTTPError as exc:
        body = exc.read().decode('utf-8', errors='replace')
        msg = body
        try:
            parsed = json.loads(body)
            if isinstance(parsed, list) and parsed:
                parsed = parsed[0]
            msg = str(parsed['error']['message'])
        except (ValueError, KeyError, TypeError):
            pass
        raise RuntimeError(f'HTTP {exc.code}: {_scrub(msg, key)}') from None
    except (URLError, TimeoutError, OSError) as exc:
        raise RuntimeError(f'Network error: {_scrub(str(exc), key)}') from None


def _is_retryable_503(err_text: str) -> bool:
    low = err_text.lower()
    return ('http 503' in low) or ('high demand' in low) or ('overloaded' in low) or ('unavailable' in low)


def _upload_audio(path: Path, key: str, max_wait: float = 300.0) -> dict[str, str]:
    size = path.stat().st_size
    if size == 0:
        raise RuntimeError(f'Empty audio part: {path.name}')
    _, headers, _ = _api_call(
        'POST',
        f'{API_BASE}/upload/v1beta/files',
        key,
        data=json.dumps({'file': {'display_name': path.name}}).encode('utf-8'),
        headers={
            'X-Goog-Upload-Protocol': 'resumable',
            'X-Goog-Upload-Command': 'start',
            'X-Goog-Upload-Header-Content-Length': str(size),
            'X-Goog-Upload-Header-Content-Type': 'audio/mpeg',
            'Content-Type': 'application/json',
        },
    )
    upload_url = {k.lower(): v for k, v in headers.items()}.get('x-goog-upload-url')
    if not upload_url:
        raise RuntimeError('Files API did not return an upload session URL.')

    with path.open('rb') as stream:
        _, _, body = _api_call(
            'POST',
            upload_url,
            key,
            data=stream,
            headers={
                'Content-Length': str(size),
                'X-Goog-Upload-Offset': '0',
                'X-Goog-Upload-Command': 'upload, finalize',
            },
            timeout=600.0,
        )

    info = json.loads(body)['file']
    waited = 0.0
    while info.get('state') == 'PROCESSING':
        if waited >= max_wait:
            _delete_file(info['name'], key)
            raise RuntimeError(f'Audio file still processing after {int(max_wait)}s.')
        time.sleep(2.0)
        waited += 2.0
        _, _, poll_body = _api_call('GET', f"{API_BASE}/v1beta/{info['name']}", key)
        info = json.loads(poll_body)

    if info.get('state') != 'ACTIVE':
        _delete_file(info['name'], key)
        raise RuntimeError(f"Audio file ended in state: {info.get('state')}")

    return {'name': info['name'], 'uri': info['uri'], 'mime_type': info.get('mimeType') or 'audio/mpeg'}


def _delete_file(name: str, key: str) -> None:
    try:
        _api_call('DELETE', f'{API_BASE}/v1beta/{name}', key, timeout=30.0)
    except Exception:
        pass


def _build_part_prompt(part_index: int, total_parts: int, start_sec: int, end_sec: int) -> str:
    start_lbl = _fmt_time(start_sec)
    end_lbl = _fmt_time(end_sec)
    return (
        f'You are analyzing ONLY the audio of part {part_index} of {total_parts} '
        f'(full-video window {start_lbl} to {end_lbl}). '
        f'Start all timestamps at {start_lbl} (full-video time, MM:SS or H:MM:SS). '
        'Do not transcribe every word. Give a concise, timestamped breakdown covering:\n'
        '1. **Background music:** genre, mood, approximate tempo (BPM/feel), volume relative to voice, changes, builds, and drops.\n'
        '2. **Sound effects (SFX):** whooshes, pops, clicks, risers, hits, chimes — what each sounds like and the exact timestamp where it lands.\n'
        '3. **Voice tone & energy:** delivery style, warmth, emphasis, shifts in energy or excitement.\n'
        '4. **Pacing:** fast/slow sections, speech speed, rhythm of pauses/cuts.\n'
        '5. **Silences:** notable pauses or dead air (with duration if noticeable).\n'
        '6. **Takeaways for Smart App PH Reels:** 2-3 short, actionable audio techniques worth copying.\n'
        'Report only what you actually hear. If a category is absent (e.g., no music or no SFX), say so plainly.'
    )


def _generate_audio_report(file_info: dict[str, str], prompt: str, model: str, key: str) -> str:
    payload = {
        'contents': [
            {
                'role': 'user',
                'parts': [
                    {'file_data': {'file_uri': file_info['uri'], 'mime_type': file_info['mime_type']}},
                    {'text': prompt},
                ],
            }
        ]
    }
    url = f'{API_BASE}/v1beta/models/{model}:generateContent'
    _, _, body = _api_call(
        'POST',
        url,
        key,
        data=json.dumps(payload).encode('utf-8'),
        headers={'Content-Type': 'application/json'},
        timeout=300.0,
    )
    data = json.loads(body)
    candidates = data.get('candidates') or []
    if not candidates:
        raise RuntimeError('Gemini returned no candidates.')
    parts = (candidates[0].get('content') or {}).get('parts') or []
    text = '\n'.join(p.get('text', '') for p in parts if p.get('text')).strip()
    if not text:
        raise RuntimeError('Gemini returned empty text.')
    return text


def _analyze_part_with_retries(
    part_path: Path,
    *,
    part_index: int,
    total_parts: int,
    start_sec: int,
    end_sec: int,
    model: str,
    key: str,
    retry_wait: int,
    max_retries: int,
) -> tuple[str | None, str | None]:
    prompt = _build_part_prompt(part_index, total_parts, start_sec, end_sec)
    attempts = max_retries + 1

    for attempt in range(1, attempts + 1):
        uploaded: dict[str, str] | None = None
        try:
            uploaded = _upload_audio(part_path, key)
            raw_text = _generate_audio_report(uploaded, prompt, model, key)
            return raw_text, None
        except Exception as exc:
            err = _scrub(str(exc), key)
            if _is_retryable_503(err) and attempt < attempts:
                print(
                    f'[audio-scan] part {part_index}/{total_parts} hit 503/high-demand; '
                    f'waiting {retry_wait}s before retry {attempt}/{max_retries}…',
                    file=sys.stderr,
                )
                time.sleep(retry_wait)
                continue
            return None, err
        finally:
            if uploaded:
                _delete_file(uploaded['name'], key)

    return None, 'Exhausted retries.'


def _download_audio(url: str, yt_dlp: str, out_dir: Path, name_override: str | None = None) -> tuple[Path, str]:
    if name_override:
        video_name = _slugify(name_override)
    else:
        # Ask yt-dlp for the title first so folder naming is predictable.
        title_proc = subprocess.run(
            [yt_dlp, '--get-title', '--no-playlist', url],
            capture_output=True,
            text=True,
            check=False,
        )
        video_name = _slugify(title_proc.stdout.strip().splitlines()[0] if title_proc.stdout.strip() else 'video')
    source_dir = out_dir / video_name / 'source'
    source_dir.mkdir(parents=True, exist_ok=True)
    tmpl = str(source_dir / 'audio.%(ext)s')
    cmd = [yt_dlp, '--no-playlist', '-f', 'bestaudio/best', '-o', tmpl, url]
    proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if proc.returncode != 0:
        raise SystemExit(f'yt-dlp failed:\n{proc.stderr.strip() or proc.stdout.strip()}')
    files = sorted(p for p in source_dir.glob('audio.*') if p.is_file())
    if not files:
        raise SystemExit('yt-dlp succeeded but no audio file was found.')
    return files[0], video_name


def _split_audio(input_path: Path, ffmpeg: str, parts_dir: Path, segment_seconds: int) -> list[Path]:
    parts_dir.mkdir(parents=True, exist_ok=True)
    for old in parts_dir.glob('part_*.mp3'):
        old.unlink()
    pattern = str(parts_dir / 'part_%03d.mp3')
    cmd = [
        ffmpeg,
        '-hide_banner',
        '-loglevel',
        'error',
        '-y',
        '-i',
        str(input_path),
        '-vn',
        '-ac',
        '1',
        '-b:a',
        '64k',
        '-f',
        'segment',
        '-segment_time',
        str(segment_seconds),
        '-reset_timestamps',
        '1',
        pattern,
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if proc.returncode != 0:
        raise SystemExit(f'ffmpeg failed:\n{proc.stderr.strip() or proc.stdout.strip()}')
    parts = sorted(parts_dir.glob('part_*.mp3'))
    if not parts:
        raise SystemExit('ffmpeg produced no MP3 parts.')
    return parts


def _summarize_techniques(combined_notes: str, model: str, key: str) -> str | None:
    prompt = (
        'Based ONLY on the audio scan notes below from a reference video, write a tight '
        'bullet list (5-8 bullets) titled "Audio techniques to copy for Smart App PH Reels" '
        'tailored to short vertical Taglish marketing reels for Filipino shop owners. '
        'Include specific music, SFX timing, voice energy, pacing, and silence ideas.\n\n'
        f'{combined_notes[:24000]}'
    )
    payload = {'contents': [{'role': 'user', 'parts': [{'text': prompt}]}]}
    url = f'{API_BASE}/v1beta/models/{model}:generateContent'
    try:
        _, _, body = _api_call(
            'POST',
            url,
            key,
            data=json.dumps(payload).encode('utf-8'),
            headers={'Content-Type': 'application/json'},
            timeout=120.0,
        )
        data = json.loads(body)
        parts = ((data.get('candidates') or [{}])[0].get('content') or {}).get('parts') or []
        return '\n'.join(p.get('text', '') for p in parts if p.get('text')).strip() or None
    except Exception:
        return None


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog='audio_scan.py',
        description=(
            'Download/extract audio from a video into 5-minute mono 64k MP3 parts with '
            '~/bin/ffmpeg and analyze music, SFX, voice tone/energy, pacing, and silences '
            'using Gemini (reading GEMINI_API_KEY and WATCH_GEMINI_MODEL from ~/.config/watch/.env).'
        ),
    )
    parser.add_argument('source', help='Local video/audio file path or URL')
    parser.add_argument(
        '--name',
        default=None,
        help='Optional output folder name under --out-root (prevents collisions when files share names like video.mp4)',
    )
    parser.add_argument(
        '--out-root',
        default='watch-runs/audio',
        help='Base output folder (default: watch-runs/audio). Writes <out-root>/<VIDEO_NAME>/AUDIO_REPORT.md',
    )
    parser.add_argument(
        '--segment-seconds',
        type=int,
        default=DEFAULT_SEGMENT_SECONDS,
        help='Length of each mono 64k MP3 part in seconds (default: 300 = 5 minutes)',
    )
    parser.add_argument(
        '--model',
        default=None,
        help='Override WATCH_GEMINI_MODEL for this run (default: setting from ~/.config/watch/.env)',
    )
    parser.add_argument(
        '--retry-wait',
        type=int,
        default=DEFAULT_RETRY_WAIT,
        help='Seconds to wait before retrying a 503/high-demand error (default: 60)',
    )
    parser.add_argument(
        '--max-retries',
        type=int,
        default=DEFAULT_MAX_RETRIES,
        help='Maximum retries per part on 503/high-demand errors (default: 3)',
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.segment_seconds <= 0:
        raise SystemExit('--segment-seconds must be a positive integer.')
    if args.retry_wait < 0 or args.max_retries < 0:
        raise SystemExit('--retry-wait and --max-retries must be non-negative.')

    key, model = load_gemini_settings(args.model)
    ffmpeg = _resolve_tool('ffmpeg')
    out_root = Path(args.out_root)

    if _is_url(args.source):
        yt_dlp = _resolve_tool('yt-dlp')
        print('[audio-scan] downloading audio-only stream via yt-dlp…', file=sys.stderr)
        audio_input, video_name = _download_audio(args.source, yt_dlp, out_root, name_override=args.name)
    else:
        audio_input = Path(args.source).expanduser().resolve()
        if not audio_input.is_file():
            raise SystemExit(f'Input file not found: {audio_input}')
        if args.name:
            video_name = _slugify(args.name)
        elif audio_input.stem.lower() in {'video', 'audio', 'input', 'media', 'download'}:
            # Include parent directories so different watch-*/download/run-*/video.mp4 files do not collide.
            parts = [p for p in audio_input.parts[-4:-1] if p not in {'/', 'download'}]
            video_name = _slugify('_'.join(parts[-2:] + [audio_input.stem])) if parts else _slugify(audio_input.stem)
        else:
            video_name = _slugify(audio_input.stem)

    run_dir = out_root / video_name
    parts_dir = run_dir / 'parts'
    print(f'[audio-scan] splitting audio into {args.segment_seconds}s mono 64k MP3 parts…', file=sys.stderr)
    parts = _split_audio(audio_input, ffmpeg, parts_dir, args.segment_seconds)
    total_parts = len(parts)

    report_sections: list[str] = []
    failed_parts: list[tuple[str, str, str]] = []
    successful_notes: list[str] = []

    for idx, part_path in enumerate(parts, start=1):
        start_sec = (idx - 1) * args.segment_seconds
        end_sec = idx * args.segment_seconds
        window = f'{_fmt_time(start_sec)}–{_fmt_time(end_sec)}'
        print(f'[audio-scan] analyzing part {idx}/{total_parts} ({window}) with {model}…', file=sys.stderr)
        text, error = _analyze_part_with_retries(
            part_path,
            part_index=idx,
            total_parts=total_parts,
            start_sec=start_sec,
            end_sec=end_sec,
            model=model,
            key=key,
            retry_wait=args.retry_wait,
            max_retries=args.max_retries,
        )
        if error is not None or text is None:
            failed_parts.append((part_path.name, window, error or 'Unknown error'))
            report_sections.append(f'## Part {idx} ({window}) — FAILED\n\n- Error: `{error}`\n')
        else:
            successful_notes.append(f'### Part {idx} ({window})\n{text}')
            report_sections.append(f'## Part {idx} ({window})\n\n{text}\n')

    techniques_section = (
        '## Audio techniques to copy for Smart App PH Reels\n\n'
        '_No successful audio parts were returned to summarize._\n'
    )
    if successful_notes:
        summary = _summarize_techniques('\n\n'.join(successful_notes), model, key)
        if summary:
            techniques_section = (
                summary
                if summary.lstrip().startswith('#')
                else f'## Audio techniques to copy for Smart App PH Reels\n\n{summary}\n'
            )
        else:
            techniques_section = (
                '## Audio techniques to copy for Smart App PH Reels\n\n'
                '- Review the part-by-part notes above for music drops, SFX hit points, '
                'voice energy shifts, and pause rhythm to adapt for Smart App PH Reels.\n'
            )

    failed_section = ''
    if failed_parts:
        lines = ['## Failed Parts', '']
        for name, window, err in failed_parts:
            lines.append(f'- `{name}` ({window}): `{err}`')
        failed_section = '\n'.join(lines) + '\n\n'

    header = (
        f'# Audio Report: {video_name}\n\n'
        f'- **Source:** {args.source}\n'
        f'- **Model:** `{model}`\n'
        f'- **Parts:** {total_parts} ({args.segment_seconds}s mono 64 kbps MP3 each)\n'
        f'- **Succeeded:** {total_parts - len(failed_parts)} / {total_parts}\n\n'
        '---\n\n'
    )

    report_path = run_dir / 'AUDIO_REPORT.md'
    report_path.write_text(
        header + failed_section + '\n'.join(report_sections) + '\n---\n\n' + techniques_section,
        encoding='utf-8',
    )
    print(f'[audio-scan] wrote {report_path}', file=sys.stderr)
    return 0 if not failed_parts else 2


if __name__ == '__main__':
    raise SystemExit(main())
