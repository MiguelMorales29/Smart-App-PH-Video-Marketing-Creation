// Shot 03 (3.84 - 8.28s, f115-248, dur=133): "Sa Smart App PH, hindi mo na kailangang isulat ang sales mo sa notebook."
// The notebook tears open down the middle and Ate Joy's tilted 3D phone punches through with POS ringing up.
import React from 'react';
import { AbsoluteFill, useCurrentFrame } from 'remotion';
import { at, ease, live, mix } from '../../../kit/motion';
import { HeldPhone, Prop, ScreenClip } from '../components/KitV3';
import { SurfaceGround, WarmWall, YellowStrip } from '../components/StageV3';

export const Shot03: React.FC = () => {
  const f = useCurrentFrame();
  const tearP = at(f, 0, 22, ease.inOut);
  const phoneP = at(f, 4, 16, ease.back);
  const camP = at(f, 0, 133, ease.out);
  const idle = live(f, { drift: 5, push: 0, roll: 0.3, seed: 33 });

  const tiltY = mix(phoneP, -28, -11) + Math.sin(f * 0.045) * 3;
  const tiltX = mix(phoneP, 12, 4) + Math.cos(f * 0.04) * 1.5;

  return (
    <AbsoluteFill style={{ overflow: 'hidden', background: '#102044' }}>
      <AbsoluteFill style={{ transform: `scale(${mix(camP, 1.08, 1.0)}) translate3d(${idle.x}px, ${mix(camP, 20, -14) + idle.y}px, 0)` }}>
        <WarmWall tone="navy" />

        {/* Subtle torn notebook backdrop behind the hero phone — flies apart as the phone punches through */}
        <div
          style={{
            position: 'absolute',
            left: -40 - tearP * 680,
            top: 420 - tearP * 90,
            width: 620,
            height: 780,
            overflow: 'hidden',
            opacity: Math.max(0, 1 - tearP * 0.72),
            transform: `rotate(${-6 - tearP * 22}deg) scale(${mix(tearP, 1.25, 1.45)})`,
            zIndex: 55,
            pointerEvents: 'none',
          }}
        >
          <Prop name="notebook-orders-page" width={1180} style={{ left: 0, top: 0 }} />
        </div>
        <div
          style={{
            position: 'absolute',
            left: 520 + tearP * 680,
            top: 420 - tearP * 70,
            width: 620,
            height: 780,
            overflow: 'hidden',
            opacity: Math.max(0, 1 - tearP * 0.72),
            transform: `rotate(${6 + tearP * 24}deg) scale(${mix(tearP, 1.25, 1.45)})`,
            zIndex: 55,
            pointerEvents: 'none',
          }}
        >
          <Prop name="notebook-orders-page" width={1180} style={{ left: -560, top: 0 }} />
        </div>

        {/* Counter at bottom hides arm end cleanly */}
        <SurfaceGround kind="wood-counter" top={1450} zIndex={44} />

        {/* Hero 3D HeldPhone punching through with real POS ring-up clip (loops so screen never freezes) */}
        <HeldPhone
          width={565}
          tiltX={tiltX}
          tiltY={tiltY}
          tiltZ={mix(phoneP, -8, -3)}
          hold={{ who: 'ate', thumb: 'left' }}
          style={{
            left: 255,
            top: mix(phoneP, 400, 270),
            zIndex: 36,
            transform: `scale(${mix(phoneP, 0.72, 1.0)})`,
          }}
        >
          <ScreenClip clip="screens/owner-pos-ring-up.mp4" from={14} speed={0.75} loop />
        </HeldPhone>

        {/* Official Owner pill label — clear of phone screen */}
        <Prop
          name="label-owner"
          width={265}
          style={{
            left: 745,
            top: 232,
            zIndex: 62,
            transform: `scale(${mix(at(f, 18, 10, ease.back), 0, 1)}) rotate(2.5deg)`,
          }}
        />
      </AbsoluteFill>

      <YellowStrip
        text="SMART APP PH"
        fontSize={38}
        rotate={-1.8}
        delay={8}
        style={{ left: 72, top: 236 }}
      />
    </AbsoluteFill>
  );
};

