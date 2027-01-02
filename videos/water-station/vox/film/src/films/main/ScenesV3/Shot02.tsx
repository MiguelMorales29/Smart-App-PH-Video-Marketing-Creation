// Shot 02 (1.80 - 3.84s, f54-115, dur=61): "Manual pa rin ba ang workflow mo?"
// Overhead kraft desk: giant tilted notebook, pencil scribbles & crosses out, old red phone rings & shakes, Ate Joy worried behind it.
import React from 'react';
import { AbsoluteFill, useCurrentFrame } from 'remotion';
import { at, ease, live, mix } from '../../../kit/motion';
import { Person, Prop } from '../components/KitV3';
import { SurfaceGround, WarmWall, YellowStrip } from '../components/StageV3';

export const Shot02: React.FC = () => {
  const f = useCurrentFrame();
  const camP = at(f, 0, 61, ease.inOut);
  const camZoom = mix(camP, 1.04, 1.11);
  const camRot = mix(camP, -1.6, 1.4);
  const idle = live(f, { drift: 5, push: 0, roll: 0.2, seed: 22 });

  const bookIn = at(f, 0, 10, ease.back);
  // Pencil scribbles across notebook starting f4 and again f34
  const scribble = f < 30
    ? Math.sin(f * 0.72) * 34
    : Math.sin((f - 30) * 0.85) * 44;
  const scribbleY = mix(at(f, 4, 48, ease.out), 0, 95);

  // Old red telephone rings & shakes around f17..f50 ("pa rin ba ang workflow")
  const ringing = f >= 14 && f <= 52;
  const ringVib = ringing ? Math.sin(f * 2.4) * 7 : 0;
  const phoneIn = at(f, 6, 11, ease.back);

  return (
    <AbsoluteFill style={{ overflow: 'hidden', background: '#B4844D' }}>
      <AbsoluteFill
        style={{
          transform: `scale(${camZoom}) rotate(${camRot}deg) translate3d(${idle.x}px, ${idle.y}px, 0)`,
        }}
      >
        <WarmWall tone="kraft" />

        {/* Ate Joy worried behind the desk — 580 px wide, waist hidden by desk */}
        <Person
          name="ate-worried-hand-up"
          width={580}
          style={{ left: 26, top: 360, zIndex: 18 }}
        />

        {/* Grounded wooden desk covering waist */}
        <SurfaceGround kind="desk" top={968} zIndex={24} />

        {/* Giant tilted orders notebook (lifted so TOTAL = ??? clears caption) */}
        <div
          style={{
            position: 'absolute',
            left: 110,
            top: 705,
            width: 780,
            height: 670,
            zIndex: 32,
            transform: `translateY(${mix(bookIn, 180, 0)}px) rotate(${mix(bookIn, -14, -5)}deg) scale(${mix(bookIn, 0.9, 1)})`,
            filter: 'drop-shadow(0 24px 38px rgba(0,0,0,0.38))',
          }}
        >
          <Prop name="notebook-orders-page" width={780} style={{ left: 0, top: 0 }} />
          {/* Animated red cross-out stroke */}
          <svg
            width="780"
            height="670"
            viewBox="0 0 780 670"
            style={{ position: 'absolute', inset: 0, pointerEvents: 'none' }}
          >
            <path
              d={`M 135 305 L ${mix(at(f, 6, 20, ease.out), 135, 650)} 278`}
              stroke="#C81E1E"
              strokeWidth="12"
              strokeLinecap="round"
              opacity={f >= 6 ? 0.92 : 0}
            />
            <path
              d={`M 140 440 L ${mix(at(f, 28, 22, ease.out), 140, 620)} 465`}
              stroke="#C81E1E"
              strokeWidth="11"
              strokeLinecap="round"
              opacity={f >= 28 ? 0.88 : 0}
            />
          </svg>
        </div>

        {/* Pencil actively scribbling */}
        <Prop
          name="pencil"
          width={360}
          style={{
            left: 410 + scribble,
            top: 845 + scribbleY,
            zIndex: 42,
            transform: `rotate(${-28 + Math.sin(f * 0.6) * 5}deg)`,
          }}
        />

        {/* Old red telephone ringing & shaking */}
        <div
          style={{
            position: 'absolute',
            left: 590,
            top: 430,
            width: 390,
            height: 390,
            zIndex: 34,
            transform: `translateX(${mix(phoneIn, 240, 0)}px) rotate(${8 + ringVib}deg)`,
          }}
        >
          {/* Ring arcs when ringing */}
          {ringing && (
            <>
              <div
                style={{
                  position: 'absolute',
                  left: -26,
                  top: -18,
                  width: 440,
                  height: 430,
                  borderRadius: '50%',
                  border: '7px solid #FFD60A',
                  opacity: 0.45 + 0.45 * Math.abs(Math.sin(f * 0.55)),
                  transform: `scale(${0.92 + 0.08 * Math.sin(f * 0.55)})`,
                }}
              />
            </>
          )}
          <Prop name="old-red-telephone" width={390} style={{ left: 0, top: 0 }} />
        </div>
      </AbsoluteFill>

      <YellowStrip
        text="MANUAL PA RIN?"
        fontSize={37}
        rotate={2.1}
        delay={2}
        style={{ right: 64, top: 238 }}
      />
    </AbsoluteFill>
  );
};

