// Render Water Station Vox Variant 2, Round 3 preview (720x1280, 30 fps, 89.0s) in 6 parts
// using Remotion renderFrames() + ~/bin/ffmpeg (avoids @remotion/compositor-darwin-x64 SIGABRT on macOS 12).
//
// Usage:
//   node scripts/render-v3-preview.mjs             # render all 6 parts + mix audio + mux
//   node scripts/render-v3-preview.mjs --part 3    # re-render ONLY part 3 + mix/mux
//   node scripts/render-v3-preview.mjs --mux-only  # re-concat existing 6 parts + mix audio + mux
import { bundle } from '@remotion/bundler';
import { renderFrames, selectComposition } from '@remotion/renderer';
import { spawnSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';

const CHROME = process.env.CINETIC_BROWSER || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const ROOT = path.resolve(process.cwd());
const PARTS_DIR = path.join(ROOT, 'out', 'v3-parts');
const OUT_MP4 = path.join(ROOT, 'out', 'variant-2-preview.mp4');
const FFMPEG = fs.existsSync(path.join(process.env.HOME || '', 'bin', 'ffmpeg'))
  ? path.join(process.env.HOME || '', 'bin', 'ffmpeg')
  : 'ffmpeg';
const FFPROBE = fs.existsSync(path.join(process.env.HOME || '', 'bin', 'ffprobe'))
  ? path.join(process.env.HOME || '', 'bin', 'ffprobe')
  : 'ffprobe';

const PARTS = [
  { n: 1, start: 0, end: 444 },
  { n: 2, start: 445, end: 889 },
  { n: 3, start: 890, end: 1334 },
  { n: 4, start: 1335, end: 1779 },
  { n: 5, start: 1780, end: 2224 },
  { n: 6, start: 2225, end: 2669 },
];

const args = process.argv.slice(2);
const muxOnly = args.includes('--mux-only');
const forceAll = args.includes('--force');
const patchIdx = args.indexOf('--patch-file');
const patchFile = patchIdx >= 0 && patchIdx + 1 < args.length ? args[patchIdx + 1] : null;
const partIdx = args.indexOf('--part');
const onlyPart = partIdx >= 0 && partIdx + 1 < args.length ? Number(args[partIdx + 1]) : null;
const concIdx = args.indexOf('--concurrency');
const CONCURRENCY = concIdx >= 0 && concIdx + 1 < args.length ? Number(args[concIdx + 1]) : 1;
const TIMEOUT_MS = Number(process.env.CINETIC_TIMEOUT || 120000);
const CHROME_GL = process.env.CINETIC_GL ? { gl: process.env.CINETIC_GL } : {};

fs.mkdirSync(PARTS_DIR, { recursive: true });

function runCmd(bin, cmdArgs, opts = {}) {
  const res = spawnSync(bin, cmdArgs, { stdio: opts.capture ? 'pipe' : 'inherit', encoding: 'utf8', maxBuffer: 64 * 1024 * 1024 });
  if (res.status !== 0) {
    throw new Error(`${path.basename(bin)} failed (code ${res.status}): ${res.stderr || ''}`);
  }
  return res;
}

if (patchFile) {
  const PY = fs.existsSync(path.join(process.env.HOME || '', '.venvs', 'paper-kit', 'bin', 'python'))
    ? path.join(process.env.HOME || '', '.venvs', 'paper-kit', 'bin', 'python')
    : 'python3';
  const badIndices = fs.readFileSync(patchFile, 'utf8')
    .split(',')
    .map((s) => s.trim())
    .filter(Boolean)
    .map(Number)
    .filter((n) => Number.isFinite(n) && n >= 0 && n < 2670);
  if (!badIndices.length) throw new Error(`No valid frame indices in ${patchFile}`);
  console.log(`\n=== Patch mode: re-rendering ${badIndices.length} glitch frame(s) with default GL, conc=1 ===`);

  const patchDir = '/tmp/v3-patch-jpegs';
  const cleanSeqDir = '/tmp/v3-clean-seq';
  fs.rmSync(patchDir, { recursive: true, force: true });
  fs.rmSync(cleanSeqDir, { recursive: true, force: true });
  fs.mkdirSync(patchDir, { recursive: true });
  fs.mkdirSync(cleanSeqDir, { recursive: true });

  console.log(`Bundling ${ROOT}...`);
  const serveUrl = await bundle({
    entryPoint: path.join(ROOT, 'src/index.ts'),
    publicDir: path.join(ROOT, 'public'),
  });
  const comp = await selectComposition({ serveUrl, id: 'v3', browserExecutable: CHROME });

  const renderBatch = async (indices) => {
    const t0 = Date.now();
    await renderFrames({
      composition: comp,
      serveUrl,
      outputDir: patchDir,
      frames: indices,
      imageFormat: 'jpeg',
      jpegQuality: 95,
      scale: 2 / 3,
      concurrency: 1,
      muted: true,
      browserExecutable: CHROME,
      timeoutInMilliseconds: TIMEOUT_MS,
      chromiumOptions: {},
      onStart: () => {},
      onFrameUpdate: (r) => {
        if (r % 25 === 0 || r === indices.length) {
          console.log(`  patched: ${r}/${indices.length} (${((Date.now() - t0) / 1000).toFixed(0)}s)`);
        }
      },
    });
  };

  await renderBatch(badIndices);

  const checkTiled = (dir) => {
    const py = `
import glob, os, re, numpy as np
from PIL import Image
bad = []
for fp in sorted(glob.glob(os.path.join("${dir}", "*.jpeg"))):
    im = np.array(Image.open(fp).convert("L").resize((180, 320)), dtype=np.float32)
    b1 = im[25:95, :]
    c1 = b1 - b1.mean()
    n1 = np.linalg.norm(c1)
    best = 0.0
    if n1 > 1e-3:
        for s in range(138, 151):
            b2 = im[s:s+70, :]
            c2 = b2 - b2.mean()
            n2 = np.linalg.norm(c2)
            if n2 > 1e-3:
                c = float((c1 * c2).sum() / (n1 * n2))
                if c > best: best = c
    l1 = float(np.abs(im[0:100, :] - im[119:219, :]).mean())
    if best > 0.90 or l1 < 2.5:
        m = re.search(r"(\\d+)", os.path.basename(fp))
        if m: bad.append(int(m.group(1)))
print(",".join(map(str, bad)))
`;
    const r = runCmd(PY, ['-c', py], { capture: true });
    return r.stdout.trim().split(',').filter(Boolean).map(Number);
  };

  for (let attempt = 1; attempt <= 3; attempt++) {
    const stillBad = checkTiled(patchDir);
    if (!stillBad.length) {
      console.log('  patch check: 0 tiled frames in patched batch!');
      break;
    }
    console.log(`  retry ${attempt}/3 for ${stillBad.length} still-tiled frame(s): ${stillBad.join(',')}`);
    await renderBatch(stillBad);
  }

  const finalStillBad = checkTiled(patchDir);
  if (finalStillBad.length) {
    throw new Error(`Patch failed: ${finalStillBad.length} frame(s) still tiled after 3 retries: ${finalStillBad.join(',')}`);
  }

  const joinedSilent = path.join(PARTS_DIR, 'joined-silent.mp4');
  const joinedClean = path.join(PARTS_DIR, 'joined-clean.mp4');
  const normWav = path.join(PARTS_DIR, 'mix-norm.wav');
  if (!fs.existsSync(joinedSilent) || !fs.existsSync(normWav)) {
    throw new Error('Missing joined-silent.mp4 or mix-norm.wav for patching');
  }

  console.log('=== Extracting joined-silent.mp4 frames ===');
  runCmd(FFMPEG, [
    '-v', 'error', '-y',
    '-i', joinedSilent,
    '-q:v', '2',
    '-start_number', '0',
    path.join(cleanSeqDir, '%04d.jpeg'),
  ]);

  let replaced = 0;
  for (const fn of fs.readdirSync(patchDir)) {
    if (!fn.endsWith('.jpeg')) continue;
    const m = fn.match(/(\d+)/);
    if (!m) continue;
    const idx = Number(m[1]);
    fs.copyFileSync(path.join(patchDir, fn), path.join(cleanSeqDir, `${String(idx).padStart(4, '0')}.jpeg`));
    replaced++;
  }
  console.log(`=== Overwrote ${replaced} frame(s) -> re-encoding joined-clean.mp4 ===`);

  runCmd(FFMPEG, [
    '-v', 'error', '-y',
    '-framerate', '30',
    '-i', path.join(cleanSeqDir, '%04d.jpeg'),
    '-vf', 'scale=720:1280',
    '-c:v', 'libx264',
    '-pix_fmt', 'yuv420p',
    '-crf', '19',
    '-preset', 'fast',
    '-an',
    '-r', '30',
    joinedClean,
  ]);

  console.log('=== Muxing clean video + existing -15 LUFS mix-norm.wav ===');
  runCmd(FFMPEG, [
    '-v', 'error', '-y',
    '-i', joinedClean,
    '-i', normWav,
    '-c:v', 'copy',
    '-c:a', 'aac', '-b:a', '192k', '-ar', '48000',
    '-movflags', '+faststart',
    '-shortest',
    OUT_MP4,
  ]);

  fs.rmSync(patchDir, { recursive: true, force: true });
  fs.rmSync(cleanSeqDir, { recursive: true, force: true });

  const probe = runCmd(FFPROBE, [
    '-v', 'error',
    '-show_entries', 'stream=codec_name,codec_type,width,height,r_frame_rate,nb_frames,duration',
    '-show_entries', 'format=duration,size',
    '-of', 'default=nw=1',
    OUT_MP4,
  ], { capture: true });
  console.log(probe.stdout);
  console.log(`PATCHED DONE -> ${OUT_MP4}`);
  process.exit(0);
}

if (!muxOnly) {
  let targetParts = onlyPart ? PARTS.filter((p) => p.n === onlyPart) : PARTS;
  if (!targetParts.length) throw new Error(`Invalid --part ${onlyPart}`);

  if (!onlyPart && !forceAll) {
    const remaining = targetParts.filter((p) => {
      const mp4 = path.join(PARTS_DIR, `part-${p.n}.mp4`);
      return !(fs.existsSync(mp4) && fs.statSync(mp4).size > 100 * 1024);
    });
    const skipped = targetParts.length - remaining.length;
    if (skipped > 0) console.log(`Skipping ${skipped} existing part(s) > 100 KB (pass --force to re-render).`);
    targetParts = remaining;
  }

  if (targetParts.length > 0) {
    console.log(`Bundling ${ROOT}...`);
    const serveUrl = await bundle({
      entryPoint: path.join(ROOT, 'src/index.ts'),
      publicDir: path.join(ROOT, 'public'),
    });

    const comp = await selectComposition({
      serveUrl,
      id: 'v3',
      browserExecutable: CHROME,
    });

    for (const part of targetParts) {
      const framesDir = path.join(PARTS_DIR, `frames-part-${part.n}`);
      const partMp4 = path.join(PARTS_DIR, `part-${part.n}.mp4`);
      fs.rmSync(framesDir, { recursive: true, force: true });
      fs.mkdirSync(framesDir, { recursive: true });

      const totalFrames = part.end - part.start + 1;
      const t0 = Date.now();
      console.log(`\n=== Part ${part.n}/6: frames ${part.start}-${part.end} (${totalFrames} frames, 720x1280, conc=${CONCURRENCY}) ===`);

      await renderFrames({
        composition: comp,
        serveUrl,
        outputDir: framesDir,
        frameRange: [part.start, part.end],
        imageFormat: 'jpeg',
        jpegQuality: 92,
        scale: 2 / 3,
        concurrency: CONCURRENCY,
        muted: true,
        browserExecutable: CHROME,
        timeoutInMilliseconds: TIMEOUT_MS,
        chromiumOptions: CHROME_GL,
        onStart: () => {},
        onFrameUpdate: (rendered) => {
          if (rendered % 50 === 0 || rendered === totalFrames) {
            process.stdout.write(`  part ${part.n}: ${rendered}/${totalFrames} (${((Date.now() - t0) / 1000).toFixed(0)}s)\n`);
          }
        },
      });

      // Sort rendered JPEGs numerically and rename sequentially to 0000.jpeg.. for rock-solid ffmpeg input
      const files = fs
        .readdirSync(framesDir)
        .filter((f) => /\.(jpe?g|png)$/i.test(f))
        .sort((a, b) => {
          const na = Number((a.match(/(\d+)/) || [0, 0])[1]);
          const nb = Number((b.match(/(\d+)/) || [0, 0])[1]);
          return na - nb;
        });

      if (files.length !== totalFrames) {
        throw new Error(`Part ${part.n} expected ${totalFrames} frames, got ${files.length}`);
      }

      const seqDir = path.join(framesDir, '_seq');
      fs.mkdirSync(seqDir, { recursive: true });
      files.forEach((f, idx) => {
        fs.renameSync(path.join(framesDir, f), path.join(seqDir, `${String(idx).padStart(4, '0')}.jpeg`));
      });

      runCmd(FFMPEG, [
        '-v', 'error', '-y',
        '-framerate', '30',
        '-i', path.join(seqDir, '%04d.jpeg'),
        '-vf', 'scale=720:1280',
        '-c:v', 'libx264',
        '-pix_fmt', 'yuv420p',
        '-crf', '20',
        '-preset', 'fast',
        '-an',
        '-r', '30',
        partMp4,
      ]);

      fs.rmSync(framesDir, { recursive: true, force: true });
      console.log(`  -> ${path.basename(partMp4)} encoded in ${((Date.now() - t0) / 1000).toFixed(1)}s`);
    }
  }
}

// Verify all 6 part MP4s exist before joining
const missingParts = PARTS.filter((p) => !fs.existsSync(path.join(PARTS_DIR, `part-${p.n}.mp4`)));
if (missingParts.length > 0) {
  if (onlyPart) {
    console.log(`Part ${onlyPart} ready (skipping mux until all 6 parts exist; missing: ${missingParts.map((p) => p.n).join(', ')})`);
    process.exit(0);
  }
  throw new Error(`Missing part(s) ${missingParts.map((p) => p.n).join(', ')}; run without --mux-only first.`);
}

console.log('\n=== Joining 6 silent video parts ===');
const concatList = path.join(PARTS_DIR, 'concat.txt');
fs.writeFileSync(
  concatList,
  PARTS.map((p) => `file '${path.join(PARTS_DIR, `part-${p.n}.mp4`).replace(/'/g, "'\\''")}'`).join('\n'),
);
const joinedSilent = path.join(PARTS_DIR, 'joined-silent.mp4');
runCmd(FFMPEG, ['-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', concatList, '-c', 'copy', '-an', joinedSilent]);

console.log('=== Mixing voice + action-synced SFX (no music) ===');
const voicePath = path.join(ROOT, 'public', 'v3', 'voice', 'voice-variant2.mp3');
const cues = JSON.parse(fs.readFileSync(path.join(ROOT, 'src', 'films', 'main', 'v3', 'sfx-cues.json'), 'utf8'));
const inputArgs = ['-i', voicePath];
const filters = [];
const mixLabels = ['[v0]'];

// Voice starts cleanly at 0.000s, untouched, resampled to 48k stereo
filters.push('[0:a]aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,apad=whole_dur=89.0,atrim=0:89.0[v0]');

cues.forEach((c, i) => {
  const sfxPath = path.join(ROOT, 'public', c.src);
  if (!fs.existsSync(sfxPath)) {
    console.warn(`  [warn] missing SFX: ${c.src}`);
    return;
  }
  const inputIdx = i + 1;
  inputArgs.push('-i', sfxPath);
  const delayMs = Math.max(0, Math.round((c.at / 30) * 1000));
  const vol = typeof c.volume === 'number' ? c.volume : 0.28;
  const parts = ['aresample=48000', 'aformat=sample_fmts=fltp:channel_layouts=stereo'];
  if (c.rate && c.rate !== 1) {
    parts.push(`asetrate=${Math.round(48000 * c.rate)}`, 'aresample=48000');
  }
  if (c.maxS) {
    parts.push(`atrim=0:${c.maxS}`, `afade=t=out:st=${Math.max(0, c.maxS - 0.15)}:d=0.15`);
  }
  parts.push(`volume=${vol.toFixed(3)}`, `adelay=${delayMs}|${delayMs}`);
  filters.push(`[${inputIdx}:a]${parts.join(',')}[s${inputIdx}]`);
  mixLabels.push(`[s${inputIdx}]`);
});

filters.push(`${mixLabels.join('')}amix=inputs=${mixLabels.length}:duration=first:dropout_transition=0:normalize=0,atrim=0:89.0[mixed]`);
const rawMixWav = path.join(PARTS_DIR, 'mix-raw.wav');
const filterScript = path.join(PARTS_DIR, 'mix.filter');
fs.writeFileSync(filterScript, filters.join(';\n'));
runCmd(FFMPEG, [
  '-v', 'error', '-y',
  ...inputArgs,
  '-filter_complex', filters.join(';'),
  '-map', '[mixed]',
  '-t', '89.0',
  '-ar', '48000',
  '-ac', '2',
  rawMixWav,
]);

console.log('=== 2-pass loudnorm (-15 LUFS, TP -1.5 dBTP) ===');
const pass1 = runCmd(FFMPEG, [
  '-hide_banner', '-i', rawMixWav,
  '-af', 'loudnorm=I=-15:TP=-1.5:LRA=11:print_format=json',
  '-f', 'null', '-',
], { capture: true });
const jsonMatch = pass1.stderr.match(/\{[\s\S]*?\}/);
let normFilter = 'loudnorm=I=-15:TP=-1.5:LRA=11';
if (jsonMatch) {
  const m = JSON.parse(jsonMatch[0]);
  normFilter = `loudnorm=I=-15:TP=-1.5:LRA=11:measured_I=${m.input_i}:measured_TP=${m.input_tp}:measured_LRA=${m.input_lra}:measured_thresh=${m.input_thresh}:offset=${m.target_offset}:linear=true`;
  console.log(`  measured input_i=${m.input_i} LUFS, input_tp=${m.input_tp} dBTP`);
}

const normWav = path.join(PARTS_DIR, 'mix-norm.wav');
runCmd(FFMPEG, ['-v', 'error', '-y', '-i', rawMixWav, '-af', normFilter, '-ar', '48000', '-ac', '2', '-t', '89.0', normWav]);

console.log('=== Muxing final 720x1280 preview MP4 ===');
runCmd(FFMPEG, [
  '-v', 'error', '-y',
  '-i', joinedSilent,
  '-i', normWav,
  '-c:v', 'copy',
  '-c:a', 'aac', '-b:a', '192k', '-ar', '48000',
  '-movflags', '+faststart',
  '-shortest',
  OUT_MP4,
]);

console.log('\n=== Verification ===');
const probe = runCmd(FFPROBE, [
  '-v', 'error',
  '-show_entries', 'stream=codec_name,codec_type,width,height,r_frame_rate,nb_frames,duration',
  '-show_entries', 'format=duration,size',
  '-of', 'default=nw=1',
  OUT_MP4,
], { capture: true });
console.log(probe.stdout);
console.log(`DONE -> ${OUT_MP4}`);

