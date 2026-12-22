import React from 'react';
import {Img, OffthreadVideo, staticFile} from 'remotion';
import {hasAsset} from '../data/availableAssets';
import {BRAND} from '../lib/brand';
import {FONTS} from '../lib/typography';

export interface SafeImageProps {
  /** Path relative to `public/stamp-story/`, e.g. `plates/coffee_cart_mid.png` */
  src: string;
  label?: string;
  style?: React.CSSProperties;
  accent?: string;
  tint?: string;
  transparent?: boolean;
}

/**
 * Renders `<Img>` when the asset is registered in `AVAILABLE_ASSETS`,
 * otherwise renders a clean labelled brand placeholder box (no 404 crashes in Studio).
 */
export const SafeImage: React.FC<SafeImageProps> = ({
  src,
  label,
  style,
  accent = BRAND.amber,
  tint = BRAND.surface,
  transparent = false,
}) => {
  if (hasAsset(src)) {
    return <Img src={staticFile(`stamp-story/${src}`)} style={style} />;
  }

  return (
    <div
      style={{
        display: 'flex',
        flexDirection: 'column',
        alignItems: 'center',
        justifyContent: 'center',
        gap: 8,
        backgroundColor: transparent ? 'rgba(19, 32, 36, 0.42)' : tint,
        border: `3px dashed ${accent}`,
        borderRadius: 18,
        padding: 12,
        boxSizing: 'border-box',
        color: BRAND.text,
        fontFamily: FONTS.ui,
        textAlign: 'center',
        overflow: 'hidden',
        ...style,
      }}
    >
      <span
        style={{
          fontSize: 24,
          fontWeight: 800,
          color: accent,
          letterSpacing: 1,
          textTransform: 'uppercase',
        }}
      >
        ASSET PLACEHOLDER
      </span>
      <span
        style={{
          fontSize: 26,
          fontWeight: 700,
          color: BRAND.text,
          wordBreak: 'break-word',
          lineHeight: 1.15,
        }}
      >
        {label ?? src}
      </span>
    </div>
  );
};

export interface SafeClipProps {
  /** Path relative to `public/stamp-story/`, e.g. `clips/wash.mp4` */
  src: string;
  label: string;
  style?: React.CSSProperties;
}

export const SafeClip: React.FC<SafeClipProps> = ({src, label, style}) => {
  if (hasAsset(src)) {
    return <OffthreadVideo src={staticFile(`stamp-story/${src}`)} muted style={style} />;
  }

  return (
    <div
      style={{
        display: 'flex',
        flexDirection: 'column',
        alignItems: 'center',
        justifyContent: 'center',
        gap: 14,
        background: `linear-gradient(155deg, ${BRAND.surface} 0%, ${BRAND.tealDark} 100%)`,
        border: `4px dashed ${BRAND.amber}`,
        borderRadius: 28,
        color: BRAND.text,
        fontFamily: FONTS.ui,
        padding: 28,
        boxSizing: 'border-box',
        textAlign: 'center',
        ...style,
      }}
    >
      <span
        style={{
          fontSize: 32,
          fontWeight: 800,
          color: BRAND.amber,
          letterSpacing: 1.5,
        }}
      >
        B-ROLL CLIP · 1.5s
      </span>
      <span style={{fontSize: 44, fontWeight: 800, lineHeight: 1.1}}>{label}</span>
      <span style={{fontSize: 28, fontWeight: 700, color: BRAND.textMuted}}>{src}</span>
    </div>
  );
};

