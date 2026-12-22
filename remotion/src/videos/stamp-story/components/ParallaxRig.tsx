import React from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
import {BRAND} from '../lib/brand';
import {easeInOutCubic} from '../lib/easing';
import {SafeImage} from './AssetPlaceholder';

export interface ParallaxLayer {
  src: string;
  /** Depth divisor: offset = cameraDelta / z (bigger z = farther away, slower parallax). */
  z: number;
  label?: string;
  tint?: string;
  accent?: string;
  transparent?: boolean;
  opacity?: number;
  style?: React.CSSProperties;
}

export interface CameraKeyframe {
  frame: number;
  x: number;
  y: number;
  zoom: number;
}

export interface DriftingOverlay {
  src: string;
  label: string;
  speedX: number; // px per frame (eased wobble added on top)
  y: number;
  width: number;
  height: number;
  opacity?: number;
}

export interface ParallaxRigProps {
  layers: ParallaxLayer[];
  keyframes: CameraKeyframe[];
  drifting?: DriftingOverlay[];
  filter?: string;
  backgroundColor?: string;
  children?: React.ReactNode;
}

/**
 * Interpolates camera keyframes with easeInOutCubic (no linear motion).
 */
const sampleCamera = (keyframes: CameraKeyframe[], frame: number) => {
  if (keyframes.length === 0) return {x: 0, y: 0, zoom: 1};
  if (frame <= keyframes[0].frame) return keyframes[0];
  if (frame >= keyframes[keyframes.length - 1].frame) return keyframes[keyframes.length - 1];

  for (let i = 0; i < keyframes.length - 1; i++) {
    const a = keyframes[i];
    const b = keyframes[i + 1];
    if (frame >= a.frame && frame <= b.frame) {
      const span = Math.max(1, b.frame - a.frame);
      const t = easeInOutCubic((frame - a.frame) / span);
      return {
        x: a.x + (b.x - a.x) * t,
        y: a.y + (b.y - a.y) * t,
        zoom: a.zoom + (b.zoom - a.zoom) * t,
      };
    }
  }
  return keyframes[keyframes.length - 1];
};

export const ParallaxRig: React.FC<ParallaxRigProps> = ({
  layers,
  keyframes,
  drifting = [],
  filter,
  backgroundColor = BRAND.dark,
  children,
}) => {
  const frame = useCurrentFrame();
  const base = keyframes[0] ?? {x: 0, y: 0, zoom: 1};
  const cam = sampleCamera(keyframes, frame);
  const deltaX = cam.x - base.x;
  const deltaY = cam.y - base.y;
  const deltaZoom = cam.zoom - 1;

  return (
    <AbsoluteFill style={{backgroundColor, overflow: 'hidden', filter}}>
      {layers.map((layer, idx) => {
        const safeZ = Math.max(0.5, layer.z);
        const ox = -deltaX / safeZ;
        const oy = -deltaY / safeZ;
        const scale = 1 + deltaZoom / safeZ + 0.08; // overscan avoids edge reveal

        return (
          <AbsoluteFill
            key={`${layer.src}-${idx}`}
            style={{
              transform: `translate(${ox.toFixed(2)}px, ${oy.toFixed(2)}px) scale(${scale.toFixed(4)})`,
              transformOrigin: 'center center',
              opacity: layer.opacity ?? 1,
              ...layer.style,
            }}
          >
            <SafeImage
              src={layer.src}
              label={layer.label ?? `${layer.src} (z=${layer.z})`}
              tint={layer.tint}
              accent={layer.accent}
              transparent={layer.transparent ?? idx > 0}
              style={{
                width: '100%',
                height: '100%',
                objectFit: 'cover',
                borderRadius: 0,
              }}
            />
          </AbsoluteFill>
        );
      })}

      {/* Optional drifting steam / cloud layers */}
      {drifting.map((item, idx) => {
        const phase = frame * 0.04 + idx * 1.9;
        const driftX = ((frame * item.speedX) % 1300) - 220 + Math.sin(phase) * 18;
        const driftY = item.y + Math.sin(phase * 0.7) * 12;
        return (
          <div
            key={`${item.src}-${idx}`}
            style={{
              position: 'absolute',
              left: 0,
              top: 0,
              width: item.width,
              height: item.height,
              transform: `translate(${driftX.toFixed(1)}px, ${driftY.toFixed(1)}px)`,
              opacity: item.opacity ?? 0.55,
              pointerEvents: 'none',
            }}
          >
            <SafeImage
              src={item.src}
              label={item.label}
              transparent
              accent={BRAND.cream}
              style={{width: '100%', height: '100%', borderRadius: 999}}
            />
          </div>
        );
      })}

      {children}
    </AbsoluteFill>
  );
};

