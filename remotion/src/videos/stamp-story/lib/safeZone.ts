import type {SafeZoneProfile} from '../data/schema';
import {VIDEO} from './brand';

export interface SafeRect {
  top: number;
  bottom: number;
  left: number;
  right: number;
  iconRail: {
    x: number;
    fromY: number;
  };
}

/** Master SAFE zone for Smart App PH 9:16 Reels (1080×1920). */
export const SAFE: SafeRect = {
  top: 270,
  bottom: 1248,
  left: 72,
  right: 1008,
  iconRail: {
    x: 860,
    fromY: 900,
  },
};

/**
 * Platform overlay profiles on 1080×1920:
 * - facebook: 14% top / 35% bottom / 6% left / 6% right + right icon rail
 * - tiktok:   14% top / 45% bottom / 11% left / 22% right
 * - shorts:   15% top / 35% bottom / 4% left / 18% right
 */
export const SAFE_PROFILES: Record<SafeZoneProfile, SafeRect> = {
  facebook: {
    top: Math.round(VIDEO.height * 0.14), // 269
    bottom: Math.round(VIDEO.height * (1 - 0.35)), // 1248
    left: Math.round(VIDEO.width * 0.06), // 65
    right: Math.round(VIDEO.width * (1 - 0.06)), // 1015
    iconRail: {x: 860, fromY: 900},
  },
  tiktok: {
    top: Math.round(VIDEO.height * 0.14), // 269
    bottom: Math.round(VIDEO.height * (1 - 0.45)), // 1056
    left: Math.round(VIDEO.width * 0.11), // 119
    right: Math.round(VIDEO.width * (1 - 0.22)), // 842
    iconRail: {x: 842, fromY: 760},
  },
  shorts: {
    top: Math.round(VIDEO.height * 0.15), // 288
    bottom: Math.round(VIDEO.height * (1 - 0.35)), // 1248
    left: Math.round(VIDEO.width * 0.04), // 43
    right: Math.round(VIDEO.width * (1 - 0.18)), // 886
    iconRail: {x: 886, fromY: 880},
  },
};

/** Conservative inner layout width that avoids icon rail & stays clean on Facebook/Shorts. */
export const SAFE_CONTENT = {
  x: SAFE.left,
  y: SAFE.top,
  width: SAFE.right - SAFE.left, // 936
  height: SAFE.bottom - SAFE.top, // 978
  /** Safe width when sitting beside the right icon rail (y >= 900). */
  leftOfRailWidth: SAFE.iconRail.x - SAFE.left - 16, // 772
} as const;


/**
 * Captions sit low, just above Facebook Reels' profile name and description band
 * (about the bottom 20% of the frame), and left of the like/comment/share rail.
 */
export const CAPTION_BOTTOM = 1525;
