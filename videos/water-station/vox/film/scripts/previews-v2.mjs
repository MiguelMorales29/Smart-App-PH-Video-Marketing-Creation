// Render Round 2 1080x1920 PNG previews for ONLY Scenes 1, 6, and 8 using Google Chrome.
import { bundle } from '@remotion/bundler';
import { renderStill, selectComposition } from '@remotion/renderer';
import fs from 'node:fs';
import path from 'node:path';

const CHROME = process.env.CINETIC_BROWSER || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const ROOT = path.resolve(process.cwd());
const OUT_DIR = path.resolve(ROOT, '../previews-v2');
const JOBS = [
  { frame: 0, file: 'scene-01.png' },
  { frame: 1, file: 'scene-06.png' },
  { frame: 2, file: 'scene-08.png' },
];

fs.mkdirSync(OUT_DIR, { recursive: true });

console.log(`Bundling ${ROOT}...`);
const serveUrl = await bundle({
  entryPoint: path.join(ROOT, 'src/index.ts'),
  publicDir: path.join(ROOT, 'public'),
});

const comp = await selectComposition({
  serveUrl,
  id: 'v2',
  browserExecutable: CHROME,
});

for (const job of JOBS) {
  const out = path.join(OUT_DIR, job.file);
  const t0 = Date.now();
  await renderStill({
    composition: comp,
    serveUrl,
    frame: job.frame,
    output: out,
    imageFormat: 'png',
    browserExecutable: CHROME,
    timeoutInMilliseconds: 60000,
    chromiumOptions: {
      gl: 'swangle',
    },
  });
  console.log(`${job.file} ok (${((Date.now() - t0) / 1000).toFixed(1)}s)`);
}
console.log('Done:', OUT_DIR);

