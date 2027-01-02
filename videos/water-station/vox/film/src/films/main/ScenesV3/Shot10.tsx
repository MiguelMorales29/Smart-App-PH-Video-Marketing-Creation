// Shot 10 (30.00 - 35.06s, f900-1052, dur=152): "Flexible din ang payment. GCash, Maya, bank transfer, or COD."
// Tilted 3D phone plays payment options; 4 payment tickets rip out on their EXACT words.
import React from 'react';
import { AbsoluteFill, useCurrentFrame } from 'remotion';
import { at, ease, live, mix } from '../../../kit/motion';
import { HeldPhone, Prop, ScreenClip } from '../components/KitV3';
import { SurfaceGround, WarmWall, YellowStrip } from '../components/StageV3';

const TICKETS = [
  { name: 'ticket-gcash', at: 53, x: 18, y: 495, rot: -7 },      // 31.76s
  { name: 'ticket-maya', at: 73, x: 695, y: 545, rot: 7 },      // 32.44s
  { name: 'ticket-bank-transfer', at: 92, x: 14, y: 830, rot: -6 }, // 33.08s
  { name: 'ticket-cod', at: 129, x: 690, y: 885, rot: 6 },      // 34.30s
];

export const Shot10: React.FC = () => {
  const f = useCurrentFrame();
  const camP = at(f, 0, 152, ease.out);
  const idle = live(f, { drift: 4, push: 0, roll: 0.25, seed: 101 });

  return (
    <AbsoluteFill style={{ overflow: 'hidden', background: '#C87816' }}>
      <AbsoluteFill style={{ transform: `scale(${mix(camP, 1.07, 1.0)}) translate3d(${idle.x}px, ${idle.y}px, 0)` }}>
        <WarmWall tone="amber" />
        <SurfaceGround kind="wood-counter" top={1455} zIndex={26} />

        {/* Centered tilted 3D phone running real payment options */}
        <HeldPhone
          width={585}
          hold={null}
          tiltX={5}
          tiltY={mix(camP, -10, 9)}
          tiltZ={-1.5}
          style={{ left: 248, top: 270, zIndex: 32 }}
        >
          <ScreenClip clip="screens/customer-payment-options.mp4" from={0} speed={1.15} />
        </HeldPhone>

        {/* 4 payment tickets rip out of screen on their exact words — zero bank numbers/QRs */}
        {TICKETS.map((t, i) => {
          if (f < t.at) return null;
          const p = at(f, t.at, 12, ease.back);
          const float = Math.sin((f - t.at) * 0.08 + i) * 6;
          return (
            <Prop
              key={t.name}
              name={t.name}
              width={345}
              style={{
                left: mix(p, 355, t.x),
                top: mix(p, 710, t.y) + float,
                zIndex: 48 + i,
                transform: `scale(${mix(p, 0.35, 1.0)}) rotate(${mix(p, 0, t.rot)}deg)`,
                opacity: Math.min(1, p * 1.8),
                filter: 'drop-shadow(0 18px 30px rgba(0,0,0,0.38))',
              }}
            />
          );
        })}

        <Prop name="label-customer" width={275} style={{ left: 735, top: 256, zIndex: 58, transform: 'rotate(2deg)' }} />
      </AbsoluteFill>

      <YellowStrip
        text="FLEXIBLE PAY"
        fontSize={38}
        rotate={-2.1}
        delay={2}
        style={{ left: 62, top: 234 }}
      />
    </AbsoluteFill>
  );
};

