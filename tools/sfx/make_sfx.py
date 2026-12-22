#!/usr/bin/env python3
"""Generate clean procedural motion-graphics SFX WAVs using Python stdlib only.

Outputs 44.1 kHz, 16-bit mono PCM WAV files into assets/audio/sfx/ by default:
  - tear.wav   : paper-rip wipe transition (~0.45s)
  - tick.wav   : crisp UI / clock tick (~0.06s)
  - count.wav  : rhythmic rolling-number blips (~1.20s)
  - whoosh.wav : smooth air slide / card swipe (~0.55s)
  - zoom.wav   : gentle upward swell for camera push-in / reveal (~0.50s)
  - stamp.wav  : rubber-stamp ink thud on paper (~0.18s)
  - pop.wav    : crisp soft card/notification pop (~0.11s)
  - ding.wav   : warm clear bell chime for wins/reveals (~0.75s)
  - typing.wav : short burst of crisp keyboard taps (~0.95s)

Zero third-party dependencies (wave, math, random, struct, argparse, pathlib).
"""

from __future__ import annotations

import argparse
import math
import random
import struct
import wave
from pathlib import Path
from typing import Callable, List

SAMPLE_RATE = 44100
MAX_INT16 = 32767
TARGET_PEAK = 0.85


def _write_wav(path: Path, samples: List[float], sample_rate: int = SAMPLE_RATE) -> None:
    """Normalize safely to TARGET_PEAK (avoiding clipping) and write 16-bit mono WAV."""
    if not samples:
        raise ValueError(f"Empty sample buffer for {path.name}")
    peak = max(abs(s) for s in samples)
    scale = (TARGET_PEAK / peak) if peak > 1e-6 else 1.0
    frames = bytearray()
    for s in samples:
        v = max(-1.0, min(1.0, s * scale))
        frames.extend(struct.pack("<h", int(round(v * MAX_INT16))))
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sample_rate)
        wf.writeframes(bytes(frames))


def _fade_edges(samples: List[float], fade_in_s: float = 0.004, fade_out_s: float = 0.008) -> List[float]:
    n = len(samples)
    fi = min(n, max(1, int(fade_in_s * SAMPLE_RATE)))
    fo = min(n, max(1, int(fade_out_s * SAMPLE_RATE)))
    for i in range(fi):
        samples[i] *= i / fi
    for i in range(fo):
        samples[n - 1 - i] *= i / fo
    return samples


def _one_pole_band(x: float, state: List[float], lp_a: float, hp_a: float) -> float:
    """Simple cascaded one-pole low-pass + high-pass filter using mutable state [lp, hp_prev_x, hp_prev_y]."""
    lp = state[0] + lp_a * (x - state[0])
    state[0] = lp
    hp = hp_a * (state[2] + lp - state[1])
    state[1] = lp
    state[2] = hp
    return hp


def make_tear(rng: random.Random) -> List[float]:
    """Crisp ripped-paper sound (~0.45s): bandpass noise with crackly grain envelope."""
    duration = 0.45
    n = int(duration * SAMPLE_RATE)
    out: List[float] = []
    state = [0.0, 0.0, 0.0]
    crackle_phase = 0.0
    crackle_freq = 32.0
    for i in range(n):
        t = i / n
        # Rising tear energy, then sharp snap/release
        env = math.sin(math.pi * min(1.0, t / 0.92)) ** 0.7
        if t > 0.78:
            env *= max(0.0, 1.0 - (t - 0.78) / 0.22)
        # Paper fiber stutter / micro-pops
        crackle_freq = 28.0 + 48.0 * t + 14.0 * math.sin(2.0 * math.pi * 6.0 * t)
        crackle_phase += crackle_freq / SAMPLE_RATE
        burst = 0.45 + 0.55 * (1.0 if (crackle_phase % 1.0) < 0.35 else 0.15)
        if rng.random() < 0.008:
            burst *= 1.9
        # Sweep brightness slightly upward as paper separates
        lp_a = 0.22 + 0.42 * t
        hp_a = 0.86 - 0.10 * t
        noise = rng.uniform(-1.0, 1.0)
        y = _one_pole_band(noise, state, lp_a, hp_a) * env * burst
        out.append(y)
    return _fade_edges(out, 0.003, 0.015)


def make_tick(rng: random.Random) -> List[float]:
    """Subtle crisp UI / clock tick (~0.06s)."""
    duration = 0.06
    n = int(duration * SAMPLE_RATE)
    out: List[float] = []
    for i in range(n):
        t_s = i / SAMPLE_RATE
        env = math.exp(-t_s * 95.0)
        body = math.sin(2.0 * math.pi * 1650.0 * t_s) * 0.75
        over = math.sin(2.0 * math.pi * 3420.0 * t_s) * 0.35 * math.exp(-t_s * 160.0)
        click = rng.uniform(-1.0, 1.0) * math.exp(-t_s * 420.0) * 0.5
        out.append((body + over + click) * env)
    return _fade_edges(out, 0.001, 0.006)


def make_count(rng: random.Random) -> List[float]:
    """Rhythmic rolling-number counter blips (~1.20s) landing on a crisp final chime tick."""
    duration = 1.20
    n = int(duration * SAMPLE_RATE)
    out = [0.0] * n
    # Schedule 15 accelerating-then-settling clicks ending cleanly near 1.06s
    hit_times: List[float] = []
    t = 0.02
    gaps = [0.10, 0.09, 0.08, 0.075, 0.07, 0.065, 0.06, 0.06, 0.06, 0.065, 0.07, 0.08, 0.09, 0.11]
    for g in gaps:
        hit_times.append(t)
        t += g
    final_time = t

    blip_len = int(0.032 * SAMPLE_RATE)
    for idx, ht in enumerate(hit_times):
        start = int(ht * SAMPLE_RATE)
        # Subtle upward pitch progression across the roll
        base_f = 920.0 + idx * 52.0
        for j in range(blip_len):
            pos = start + j
            if pos >= n:
                break
            ts = j / SAMPLE_RATE
            env = math.exp(-ts * 120.0)
            s = (
                math.sin(2.0 * math.pi * base_f * ts) * 0.72
                + rng.uniform(-1.0, 1.0) * math.exp(-ts * 380.0) * 0.28
            )
            out[pos] += s * env * (0.65 + 0.02 * idx)

    # Distinct landing ding when counter stops
    start = int(final_time * SAMPLE_RATE)
    ding_len = n - start
    for j in range(max(0, ding_len)):
        ts = j / SAMPLE_RATE
        env = math.exp(-ts * 18.0)
        s = (
            math.sin(2.0 * math.pi * 1760.0 * ts) * 0.65
            + math.sin(2.0 * math.pi * 2637.0 * ts) * 0.25 * math.exp(-ts * 28.0)
        )
        out[start + j] += s * env
    return _fade_edges(out, 0.002, 0.025)


def make_whoosh(rng: random.Random) -> List[float]:
    """Smooth swept air whoosh for card slides and whip-pan transitions (~0.55s)."""
    duration = 0.55
    n = int(duration * SAMPLE_RATE)
    out: List[float] = []
    state = [0.0, 0.0, 0.0]
    for i in range(n):
        t = i / n
        # Asymmetric swell: smooth ramp up, slightly faster tail
        env = (math.sin(math.pi * t) ** 1.65) * (0.9 + 0.25 * math.sin(math.pi * min(1.0, t * 1.4)))
        # Sweep filter brightness up across peak, then cool down
        sweep = math.sin(math.pi * t)
        lp_a = 0.03 + 0.30 * sweep
        hp_a = 0.94 - 0.14 * sweep
        noise = rng.uniform(-1.0, 1.0)
        y = _one_pole_band(noise, state, lp_a, hp_a) * env
        out.append(y)
    return _fade_edges(out, 0.006, 0.020)


def make_zoom(rng: random.Random) -> List[float]:
    """Subtle tonal + filtered air push-in swell for camera zooms and reveals (~0.50s)."""
    duration = 0.50
    n = int(duration * SAMPLE_RATE)
    out: List[float] = []
    state = [0.0, 0.0, 0.0]
    phase = 0.0
    for i in range(n):
        t = i / n
        # Gentle ease-in build peaking around 78%, then soft release
        if t < 0.78:
            env = (t / 0.78) ** 1.8
        else:
            env = math.cos(0.5 * math.pi * (t - 0.78) / 0.22) ** 1.3
        # Rising pitch glide (130 Hz -> 420 Hz)
        freq = 130.0 + 290.0 * (t ** 1.6)
        phase += 2.0 * math.pi * freq / SAMPLE_RATE
        tone = math.sin(phase) * 0.55 + math.sin(phase * 1.5) * 0.18
        # Paired rising air rush
        lp_a = 0.04 + 0.32 * (t ** 1.4)
        hp_a = 0.92 - 0.12 * t
        air = _one_pole_band(rng.uniform(-1.0, 1.0), state, lp_a, hp_a) * 0.65
        out.append((tone + air) * env)
    return _fade_edges(out, 0.006, 0.020)


def make_stamp(rng: random.Random) -> List[float]:
    """Punchy rubber-stamp ink thud on paper cardstock (~0.18s)."""
    duration = 0.18
    n = int(duration * SAMPLE_RATE)
    out: List[float] = []
    state = [0.0, 0.0, 0.0]
    phase = 0.0
    for i in range(n):
        t_s = i / SAMPLE_RATE
        # Low cardstock punch (160 Hz -> 52 Hz rapid drop)
        freq = 52.0 + 108.0 * math.exp(-t_s * 38.0)
        phase += 2.0 * math.pi * freq / SAMPLE_RATE
        thud = math.sin(phase) * math.exp(-t_s * 28.0) * 0.95
        # Short rubber slap transient
        slap = _one_pole_band(rng.uniform(-1.0, 1.0), state, 0.35, 0.68) * math.exp(-t_s * 120.0) * 0.65
        # Faint dry paper tick tail
        tail = math.sin(2.0 * math.pi * 420.0 * t_s) * math.exp(-t_s * 75.0) * 0.18
        out.append(thud + slap + tail)
    return _fade_edges(out, 0.001, 0.015)


def make_pop(rng: random.Random) -> List[float]:
    """Clean rounded card/notification pop (~0.11s)."""
    duration = 0.11
    n = int(duration * SAMPLE_RATE)
    out: List[float] = []
    phase = 0.0
    for i in range(n):
        t_s = i / SAMPLE_RATE
        freq = 280.0 + 460.0 * (1.0 - math.exp(-t_s * 42.0))
        phase += 2.0 * math.pi * freq / SAMPLE_RATE
        env = math.exp(-t_s * 34.0)
        click = rng.uniform(-1.0, 1.0) * math.exp(-t_s * 320.0) * 0.22
        out.append(math.sin(phase) * env * 0.85 + click)
    return _fade_edges(out, 0.001, 0.010)


def make_ding(rng: random.Random) -> List[float]:
    """Clear warm reveal chime (~0.75s)."""
    duration = 0.75
    n = int(duration * SAMPLE_RATE)
    out: List[float] = []
    for i in range(n):
        t_s = i / SAMPLE_RATE
        s = (
            math.sin(2.0 * math.pi * 1046.5 * t_s) * math.exp(-t_s * 4.5) * 0.65
            + math.sin(2.0 * math.pi * 1567.98 * t_s) * math.exp(-t_s * 6.5) * 0.35
            + math.sin(2.0 * math.pi * 2093.0 * t_s) * math.exp(-t_s * 9.5) * 0.20
            + rng.uniform(-1.0, 1.0) * math.exp(-t_s * 450.0) * 0.08
        )
        out.append(s)
    return _fade_edges(out, 0.0015, 0.030)


def make_typing(rng: random.Random) -> List[float]:
    """Natural short burst of keyboard taps for comment typing CTA (~0.95s)."""
    duration = 0.95
    n = int(duration * SAMPLE_RATE)
    out = [0.0] * n
    # 9 uneven taps corresponding roughly to "SMART APP"
    offsets = [0.03, 0.12, 0.22, 0.31, 0.41, 0.56, 0.66, 0.76, 0.85]
    key_len = int(0.038 * SAMPLE_RATE)
    for idx, ht in enumerate(offsets):
        start = int(ht * SAMPLE_RATE)
        state = [0.0, 0.0, 0.0]
        base_f = 1350.0 + (idx % 3) * 180.0
        vol = 0.72 + rng.uniform(-0.12, 0.14)
        for j in range(key_len):
            pos = start + j
            if pos >= n:
                break
            ts = j / SAMPLE_RATE
            env = math.exp(-ts * 165.0)
            click = _one_pole_band(rng.uniform(-1.0, 1.0), state, 0.55, 0.72) * 0.8
            thock = math.sin(2.0 * math.pi * (base_f * 0.35) * ts) * math.exp(-ts * 110.0) * 0.45
            out[pos] += (click + thock) * env * vol
    return _fade_edges(out, 0.001, 0.015)


GENERATORS: dict[str, Callable[[random.Random], List[float]]] = {
    "tear": make_tear,
    "tick": make_tick,
    "count": make_count,
    "whoosh": make_whoosh,
    "zoom": make_zoom,
    "stamp": make_stamp,
    "pop": make_pop,
    "ding": make_ding,
    "typing": make_typing,
}


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Generate procedural motion-graphics SFX WAVs (stdlib only)."
    )
    parser.add_argument(
        "--out-dir",
        default="assets/audio/sfx",
        help="Output directory for generated WAV files (default: assets/audio/sfx).",
    )
    parser.add_argument(
        "--only",
        default="",
        help="Comma-separated subset to generate (e.g. tear,tick). Default: all.",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=42,
        help="Random seed for reproducible noise textures (default: 42).",
    )
    args = parser.parse_args()

    if args.only.strip():
        names = [x.strip().lower() for x in args.only.split(",") if x.strip()]
        unknown = [x for x in names if x not in GENERATORS]
        if unknown:
            raise SystemExit(
                f"Unknown SFX name(s): {', '.join(unknown)}. Valid: {', '.join(GENERATORS)}"
            )
    else:
        names = list(GENERATORS.keys())

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    for idx, name in enumerate(names):
        rng = random.Random(args.seed + idx * 101)
        samples = GENERATORS[name](rng)
        out_path = out_dir / f"{name}.wav"
        _write_wav(out_path, samples)
        dur = len(samples) / SAMPLE_RATE
        size_kb = out_path.stat().st_size / 1024
        print(f"generated {out_path} ({dur:.2f}s, {size_kb:.1f} KB, 44.1kHz mono 16-bit)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

