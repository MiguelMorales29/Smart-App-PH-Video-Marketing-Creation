// The films in this project. Each registers as its own composition (and is reachable by the Sheet).
import type React from 'react';
import { Film, duration } from './films/main/Film';
import { FilmV2 } from './films/main/ScenesV2';
import { FilmV3, DURATION_V3 } from './films/main/FilmV3';

export const FILMS: Record<string, { component: React.FC; duration: number; fps: number; width?: number; height?: number }> = {
  // Round 1 (kept intact)
  main: { component: Film, duration, fps: 30, width: 1080, height: 1920 },
  // Round 2 previews (ONLY scenes 1, 6, 8 -> frames 0, 1, 2)
  v2: { component: FilmV2, duration: 3, fps: 30, width: 1080, height: 1920 },
  // Round 3 full preview video (89.0 s = 2670 frames @ 30 fps)
  v3: { component: FilmV3, duration: DURATION_V3, fps: 30, width: 1080, height: 1920 },
};
