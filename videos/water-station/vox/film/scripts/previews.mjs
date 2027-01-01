// Render 1080x1920 PNG preview stills for all 10 scenes using installed Google Chrome.
// Usage: node scripts/previews.mjs [sceneNumbers...]   e.g. node scripts/previews.mjs 4 6
import { bundle } from '@remotion/bundler';
import { renderStill, selectComposition } from '@remotion/renderer';
import fs from 'node:fs';
import path from 'node:path';

const CHROME = process.env.CINETIC_BROWSER || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const ROOT = path.resolve(process.cwd());
const OUT_DIR = path.resolve(ROOT, '../previews');
const PREVIEW_FRAMES = [180, 480, 780, 1080, 1380, 1680, 1980, 2280, 2580, 2880];

const args = process.argv.slice(2).map((n) => Number(n)).filter((n) => n >= 1 && n <= 10);
const targets = args.length ? args : PREVIEW_FRAMES.map((_, i) => i + 1);

fs.mkdirSync(OUT_DIR, { recursive: true });

console.log(`Bundling ${ROOT}...`);
const serveUrl = await bundle({
  entryPoint: path.join(ROOT, 'src/index.ts'),
  publicDir: path.join(ROOT, 'public'),
});

const comp = await selectComposition({
  serveUrl,
  id: 'main',
  browserExecutable: CHROME,
});

for (const n of targets) {
  const frame = PREVIEW_FRAMES[n - 1];
  const out = path.join(OUT_DIR, `scene-${String(n).padStart(2, '0')}.png`);
  const t0 = Date.now();
  await renderStill({
    composition: comp,
    serveUrl,
    frame,
    output: out,
    imageFormat: 'png',
    browserExecutable: CHROME,
    timeoutInMilliseconds: 60000,
    chromiumOptions: {
      gl: 'swangle',
    },
  });
  console.log(`scene-${String(n).padStart(2, '0')}.png ok (${((Date.now() - t0) / 1000).toFixed(1)}s)`);
}
console.log('Done:', OUT_DIR);

