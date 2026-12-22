import {Easing} from 'remotion';

/**
 * Deterministic easing helpers — ZERO linear moves allowed anywhere in StampStory.
 */
export const easeInOutCubic = (t: number): number => {
  const x = Math.max(0, Math.min(1, t));
  return x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
};

export const easeOutCubic = (t: number): number => {
  const x = Math.max(0, Math.min(1, t));
  return 1 - Math.pow(1 - x, 3);
};

export const easeInCubic = (t: number): number => {
  const x = Math.max(0, Math.min(1, t));
  return x * x * x;
};

export const easeOutBack = (t: number, overshoot = 1.70158): number => {
  const x = Math.max(0, Math.min(1, t));
  const c3 = overshoot + 1;
  return 1 + c3 * Math.pow(x - 1, 3) + overshoot * Math.pow(x - 1, 2);
};

export const easeOutQuint = Easing.out(Easing.poly(5));

export const clampedProgress = (frame: number, startFrame: number, durationFrames: number): number => {
  if (durationFrames <= 0) return frame >= startFrame ? 1 : 0;
  return Math.max(0, Math.min(1, (frame - startFrame) / durationFrames));
};

/** Deterministic mulberry32 PRNG (never use Math.random() in Remotion). */
export const mulberry32 = (seed: number): (() => number) => {
  let a = seed >>> 0;
  return () => {
    a |= 0;
    a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
};

