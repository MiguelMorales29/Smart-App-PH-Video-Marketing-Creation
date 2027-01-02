// Exact timing & SFX cues for Water Station Vox Variant 2, Round 3.
// All start times are derived directly from voice2-timing.json (30 fps, 2670 frames = 89.0 s).
import type { Cue } from '../../../kit/sound';
import sfxCuesData from './sfx-cues.json';

export const FPS = 30;
export const FILM_FRAMES = 2670; // 89.0 s

export const fSec = (s: number) => Math.round(s * FPS);
export const localF = (s: number, shotStart: number) => Math.round(s * FPS) - shotStart;

export type ShotRange = {
  id: number;
  startSec: number;
  endSec: number;
  from: number;
  end: number;
  dur: number;
};

// Exact shot boundaries from V3-BRIEF.md + voice2-timing.json
const RAW_SHOTS: [number, number, number][] = [
  [1, 0.0, 1.8],
  [2, 1.8, 3.84],
  [3, 3.84, 8.28],
  [4, 8.28, 12.94],
  [5, 12.94, 16.12],
  [6, 16.12, 19.24],
  [7, 19.24, 23.04],
  [8, 23.04, 26.16],
  [9, 26.16, 30.0],
  [10, 30.0, 35.06],
  [11, 35.06, 38.28],
  [12, 38.28, 41.04],
  [13, 41.04, 44.3],
  [14, 44.3, 49.12],
  [15, 49.12, 55.26],
  [16, 55.26, 58.44],
  [17, 58.44, 61.96],
  [18, 61.96, 65.88],
  [19, 65.88, 69.6],
  [20, 69.6, 75.14],
  [21, 75.14, 77.92],
  [22, 77.92, 82.24],
  [23, 82.24, 89.0],
];

export const SHOTS: ShotRange[] = RAW_SHOTS.map(([id, startSec, endSec]) => {
  const from = fSec(startSec);
  const end = fSec(endSec);
  return { id, startSec, endSec, from, end, dur: end - from };
});

export const shotById = (id: number): ShotRange => {
  const s = SHOTS.find((x) => x.id === id);
  if (!s) throw new Error(`Unknown shot ${id}`);
  return s;
};

// Single source of truth loaded from sfx-cues.json (shared with scripts/render-v3-preview.mjs).
export const V3_SFX_CUES: Cue[] = sfxCuesData as Cue[];
