// Shot 14 (44.30 - 49.12s, f1329-1474, dur=145): "Gusto mo pang palakihin ang benta mo? Gawin mong tindahan ang water station mo."
// Red water station flips like a 3D page (rotateY 0 -> 180deg) into the blue Tubig + Tindahan store.
import React from 'react';
import { AbsoluteFill, useCurrentFrame } from 'remotion';
import { at, ease, live, mix } from '../../../kit/motion';
import { Person, Prop } from '../components/KitV3';
import { StallFront, SurfaceGround, WarmWall, YellowStrip } from '../components/StageV3';

export const Shot14: React.FC = () => {
  const f = useCurrentFrame();
  // "Gawin mong tindahan" = 46.46s -> local 65
  const flipP = at(f, 56, 26, ease.inOut);
  const angle = mix(flipP, 0, 180);
  const showingBack = angle > 90;
  const camP = at(f, 0, 145, ease.out);
  const idle = live(f, { drift: 4, push: 0, roll: 0.2, seed: 141 });

  return (
    <AbsoluteFill style={{ overflow: 'hidden', background: showingBack ? '#16409B' : '#B8381A' }}>
      <AbsoluteFill style={{ transform: `scale(${mix(camP, 1.07, 1.0)}) translate3d(${idle.x}px, ${idle.y}px, 0)` }}>
        <WarmWall tone={showingBack ? 'blue' : 'red'} />
        <SurfaceGround kind="tile-counter" top={1488} zIndex={22} />

        {/* 3D Page-Flipping Stall Container */}
        <AbsoluteFill
          style={{
            perspective: 1800,
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'center',
          }}
        >
          <div
            style={{
              position: 'relative',
              width: 1080,
              height: 1920,
              transformStyle: 'preserve-3d',
              transform: `rotateY(${angle}deg)`,
            }}
          >
            {/* FRONT FACE: Red Water Station */}
            <AbsoluteFill style={{ backfaceVisibility: 'hidden', WebkitBackfaceVisibility: 'hidden' }}>
              <Prop name="stall-water-station-back" width={1100} style={{ left: -10, top: 530, zIndex: 10 }} />
              <Person name="ate-thumb-to-right" width={620} style={{ left: 195, top: 625, zIndex: 22 }} />
              <StallFront variant="water" width={1140} left={-30} awningTop={365} counterTop={1175} zAwning={32} zCounter={36} />
              <Prop name="product-gallon" width={275} style={{ left: 745, top: 895, zIndex: 40, transform: 'rotate(5deg)' }} />
            </AbsoluteFill>

            {/* BACK FACE: Blue Tubig + Tindahan */}
            <AbsoluteFill
              style={{
                backfaceVisibility: 'hidden',
                WebkitBackfaceVisibility: 'hidden',
                transform: 'rotateY(180deg)',
              }}
            >
              <Prop name="stall-tubig-tindahan-back" width={1100} style={{ left: -10, top: 530, zIndex: 10 }} />
              <Person name="ate-both-hands-up-excited" width={620} style={{ left: 230, top: 620, zIndex: 22 }} />
              <StallFront variant="tindahan" width={1140} left={-30} awningTop={365} counterTop={1175} zAwning={32} zCounter={36} />
              <Prop name="product-bigas" width={205} style={{ left: 48, top: 960, zIndex: 42, transform: 'rotate(-4deg)' }} />
              <Prop name="product-ice" width={215} style={{ left: 235, top: 1015, zIndex: 43, transform: 'rotate(3deg)' }} />
              <Prop name="product-itlog" width={245} style={{ left: 735, top: 1060, zIndex: 42, transform: 'rotate(-3deg)' }} />
              <Prop name="product-flan" width={190} style={{ left: 765, top: 950, zIndex: 43, transform: 'rotate(6deg)' }} />
            </AbsoluteFill>
          </div>
        </AbsoluteFill>
      </AbsoluteFill>

      <YellowStrip
        text="PALAKIHIN BENTA!"
        fontSize={34}
        rotate={-1.5}
        delay={2}
        style={{ left: 195, top: 230 }}
      />
    </AbsoluteFill>
  );
};

