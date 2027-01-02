// Render 3 full-size 1080x1920 stills per shot (start, middle, end) + a shrunk 270x480 readability sheet.
// Usage: node scripts/stills-v3.mjs --group 1|2|3|4   OR   node scripts/stills-v3.mjs --shots 1,3,5
import { bundle } from '@remotion/bundler';
import { renderStill, selectComposition } from '@remotion/renderer';
import { spawnSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';

const CHROME = process.env.CINETIC_BROWSER || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const ROOT = path.resolve(process.cwd());
const OUT_DIR = path.join(ROOT, 'out', 'stills-v3');
const FFMPEG = fs.existsSync(path.join(process.env.HOME || '', 'bin', 'ffmpeg'))
  ? path.join(process.env.HOME || '', 'bin', 'ffmpeg')
  : 'ffmpeg';

const SHOT_FRAMES = [
  [1, 0, 54], [2, 54, 115], [3, 115, 248], [4, 248, 388], [5, 388, 484], [6, 484, 577],
  [7, 577, 691], [8, 691, 785], [9, 785, 900], [10, 900, 1052], [11, 1052, 1148], [12, 1148, 1231],
  [13, 1231, 1329], [14, 1329, 1474], [15, 1474, 1658], [16, 1658, 1753], [17, 1753, 1859], [18, 1859, 1976],
  [19, 1976, 2088], [20, 2088, 2254], [21, 2254, 2338], [22, 2338, 2467], [23, 2467, 2670],
];

const GROUPS = {
  1: [1, 2, 3, 4, 5, 6],
  2: [7, 8, 9, 10, 11, 12],
  3: [13, 14, 15, 16, 17, 18],
  4: [19, 20, 21, 22, 23],
};

const args = process.argv.slice(2);
const opt = (name) => {
  const i = args.indexOf(`--${name}`);
  return i >= 0 && i + 1 < args.length ? args[i + 1] : null;
};

const groupArg = opt('group');
const shotsArg = opt('shots');
let targetIds = [];
if (shotsArg) {
  targetIds = shotsArg.split(',').map((x) => Number(x.trim())).filter(Boolean);
} else if (groupArg && GROUPS[Number(groupArg)]) {
  targetIds = GROUPS[Number(groupArg)];
} else {
  targetIds = GROUPS[1];
}

fs.mkdirSync(OUT_DIR, { recursive: true });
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

const rendered = [];
for (const id of targetIds) {
  const row = SHOT_FRAMES.find((r) => r[0] === id);
  if (!row) continue;
  const [, start, end] = row;
  const pad = Math.min(8, Math.floor((end - start) / 6));
  const picks = [
    { label: 'a', frame: start + pad },
    { label: 'b', frame: Math.floor((start + end) / 2) },
    { label: 'c', frame: Math.max(start, end - pad - 1) },
  ];
  for (const p of picks) {
    const out = path.join(OUT_DIR, `shot-${String(id).padStart(2, '0')}-${p.label}.png`);
    const t0 = Date.now();
    await renderStill({
      composition: comp,
      serveUrl,
      frame: p.frame,
      output: out,
      imageFormat: 'png',
      browserExecutable: CHROME,
      timeoutInMilliseconds: 90000,
      chromiumOptions: { gl: 'swangle' },
    });
    rendered.push(out);
    console.log(`${path.basename(out)} (f${p.frame}) ok (${((Date.now() - t0) / 1000).toFixed(1)}s)`);
  }
}

// Build a shrunk 270x480-per-cell readability sheet (3 cols per row, or 6 cols for full group)
const cols = 3;
const sheetName = groupArg ? `group-${groupArg}-phone.jpg` : `shots-${targetIds.join('-')}-phone.jpg`;
const sheetPath = path.join(OUT_DIR, sheetName);
const listFile = path.join(OUT_DIR, '.sheet-list.txt');
const inputs = [];
const filterParts = [];
rendered.forEach((f, idx) => {
  inputs.push('-i', f);
  filterParts.push(`[${idx}:v]scale=270:480[s${idx}]`);
});
const rows = Math.ceil(rendered.length / cols);
const layoutParts = [];
for (let i = 0; i < rendered.length; i++) {
  const col = i % cols;
  const row = Math.floor(i / cols);
  layoutParts.push(`${col * 276}_${row * 486}`);
}
// Pad missing cells visually by using a clean slate canvas via xstack fill
const stackLabels = rendered.map((_, i) => `[s${i}]`).join('');
const filterComplex = `${filterParts.join(';')};${stackLabels}xstack=inputs=${rendered.length}:layout=${layoutParts.join('|')}:fill=#0B1324[out]`;
const res = spawnSync(
  FFMPEG,
  ['-v', 'error', '-y', ...inputs, '-filter_complex', filterComplex, '-map', '[out]', '-frames:v', '1', '-q:v', '3', sheetPath],
  { stdio: 'inherit' },
);
if (res.status === 0) {
  console.log(`Phone-size sheet: ${sheetPath} (${cols}x${rows} cells at 270x480)`);
} else {
  console.warn('Warning: failed to build phone-size sheet');
}

