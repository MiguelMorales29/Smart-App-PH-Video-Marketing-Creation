import {continueRender, delayRender, staticFile} from 'remotion';
import type {CSSProperties} from 'react';
import {BRAND} from './brand';

/**
 * Fonts are served from remotion/public/fonts (OFL-licensed woff2 files) so
 * renders never depend on a network fetch from inside the headless browser.
 */
const LOCAL_FONTS: {family: string; file: string; weight: string}[] = [
  {family: 'Bricolage Grotesque', file: 'fonts/BricolageGrotesque-800.woff2', weight: '800'},
  {family: 'Anton', file: 'fonts/Anton-400.woff2', weight: '400'},
  {family: 'Plus Jakarta Sans', file: 'fonts/PlusJakartaSans-700.woff2', weight: '700'},
  {family: 'Plus Jakarta Sans', file: 'fonts/PlusJakartaSans-800.woff2', weight: '800'},
];

if (typeof document !== 'undefined' && typeof FontFace !== 'undefined') {
  const handle = delayRender('Loading local fonts');
  Promise.all(
    LOCAL_FONTS.map(async (f) => {
      const face = new FontFace(f.family, `url(${staticFile(f.file)}) format('woff2')`, {weight: f.weight});
      await face.load();
      document.fonts.add(face);
    }),
  )
    .then(() => continueRender(handle))
    .catch((err) => {
      console.error('Font load failed', err);
      continueRender(handle);
    });
}

const bricolage = {fontFamily: "'Bricolage Grotesque'"};
const anton = {fontFamily: "'Anton'"};
const jakarta = {fontFamily: "'Plus Jakarta Sans'"};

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

