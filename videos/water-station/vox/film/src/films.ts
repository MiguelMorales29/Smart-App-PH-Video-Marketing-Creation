// The films in this project. Each registers as its own composition (and is reachable by the Sheet).
import type React from 'react';
import { Film, duration } from './films/main/Film';
import { FilmV2 } from './films/main/ScenesV2';

export const FILMS: Record<string, { component: React.FC; duration: number; fps: number; width?: number; height?: number }> = {
  // Round 1 (kept intact)
  main: { component: Film, duration, fps: 30, width: 1080, height: 1920 },
  // Round 2 previews (ONLY scenes 1, 6, 8 -> frames 0, 1, 2)
  v2: { component: FilmV2, duration: 3, fps: 30, width: 1080, height: 1920 },
};
