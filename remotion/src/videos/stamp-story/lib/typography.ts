import {loadFont as loadBricolage} from '@remotion/google-fonts/BricolageGrotesque';
import {loadFont as loadAnton} from '@remotion/google-fonts/Anton';
import {loadFont as loadPlusJakarta} from '@remotion/google-fonts/PlusJakartaSans';
import type {CSSProperties} from 'react';
import {BRAND} from './brand';

const bricolage = loadBricolage('normal', {
  weights: ['800'],
  subsets: ['latin'],
});

const anton = loadAnton('normal', {
  weights: ['400'],
  subsets: ['latin'],
});

const jakarta = loadPlusJakarta('normal', {
  weights: ['700', '800'],
  subsets: ['latin'],
});

export const FONTS = {
  display: `${bricolage.fontFamily}, ${anton.fontFamily}, sans-serif`,
  displayFallback: `${anton.fontFamily}, sans-serif`,
  ui: `${jakarta.fontFamily}, sans-serif`,
} as const;

export const TYPE = {
  hook: {
    fontFamily: FONTS.display,
    fontSize: 164, // 150-180 px
    fontWeight: 800,
    lineHeight: 1.05,
    letterSpacing: -3,
  } satisfies CSSProperties,
  keyword: {
    fontFamily: FONTS.display,
    fontSize: 118, // 110-130 px
    fontWeight: 800,
    lineHeight: 1.05,
    letterSpacing: -2,
  } satisfies CSSProperties,
  caption: {
    fontFamily: FONTS.ui,
    fontSize: 66,
    fontWeight: 800,
    lineHeight: 1.15,
    letterSpacing: -0.5,
  } satisfies CSSProperties,
  label: {
    fontFamily: FONTS.ui,
    fontSize: 56,
    fontWeight: 700,
    lineHeight: 1.15,
    letterSpacing: -0.3,
  } satisfies CSSProperties,
} as const;

/**
 * High-contrast dark stroke + hard drop shadow (paint-order: stroke fill).
 * No thin weights, no gradient text, no glow halos.
 */
export const strokeShadowStyle = (
  strokeColor: string = BRAND.dark,
  strokePx = 10,
): CSSProperties => ({
  WebkitTextStroke: `${strokePx}px ${strokeColor}`,
  paintOrder: 'stroke fill',
  textShadow: '0 6px 0 rgba(0,0,0,0.35)',
});

/**
 * High-contrast dark rounded container (#0B1315 at 88%, 24 px radius).
 */
export const contrastBoxStyle = (padding = '16px 26px'): CSSProperties => ({
  backgroundColor: 'rgba(11, 19, 21, 0.88)',
  borderRadius: 24,
  padding,
});

