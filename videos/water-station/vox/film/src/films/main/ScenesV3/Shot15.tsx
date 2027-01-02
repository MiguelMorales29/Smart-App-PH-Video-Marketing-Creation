// Shot 15 (49.12 - 55.26s, f1474-1658, dur=184): "Tube ice, bigas, itlog, pati homemade leche flan, pwede mong idagdag sa menu mo anytime."
// Real-scale grocery props drop on the counter on their EXACT words, then fly into the owner phone's product list on "idagdag" (53.46s -> local 130).
import React from 'react';
import { AbsoluteFill, useCurrentFrame } from 'remotion';
import { at, ease, live, mix } from '../../../kit/motion';
import { HeldPhone, Prop, ScreenClip } from '../components/KitV3';
import { SurfaceGround, WarmWall, YellowStrip } from '../components/StageV3';

const ITEMS = [
  { name: 'product-ice', dropAt: 0, flyAt: 128, w: 230, landX: 38, landY: 575, rot: -5 },      // Tube ice 49.12s
  { name: 'product-bigas', dropAt: 28, flyAt: 134, w: 215, landX: 280, landY: 445, rot: 3 },    // bigas 50.04s
  { name: 'product-itlog', dropAt: 48, flyAt: 140, w: 255, landX: 30, landY: 965, rot: -3 },    // itlog 50.72s
  { name: 'product-flan', dropAt: 84, flyAt: 146, w: 215, landX: 288, landY: 970, rot: 5 },     // leche flan 52.08s
];

export const Shot15: React.FC = () => {
  const f = useCurrentFrame();
  const camP = at(f, 0, 184, ease.inOut);
  const idle = live(f, { drift: 4, push: 0, roll: 0.2, seed: 151 });

  return (
    <AbsoluteFill style={{ overflow: 'hidden', background: '#B4844D' }}>
      <AbsoluteFill style={{ transform: `translate3d(${mix(camP, 26, -24) + idle.x}px, ${idle.y}px, 0) scale(${mix(camP, 1.0, 1.05)})` }}>
        <WarmWall tone="kraft" />
        <SurfaceGround kind="wood-counter" top={1265} zIndex={18} />

        {/* Right: tilted 3D Owner phone adding groceries to menu */}
        <HeldPhone
          width={530}
          hold={null}
          tiltX={5}
          tiltY={-12}
          tiltZ={2}
          style={{ left: 515, top: 325, zIndex: 28 }}
        >
          <ScreenClip clip="screens/owner-add-groceries-to-menu.mp4" from={0} speed={0.55} />
        </HeldPhone>

        <Prop name="label-owner" width={250} style={{ left: 745, top: 240, zIndex: 52, transform: 'rotate(2deg)' }} />

        {/* 4 real-scale grocery props drop on exact words, then fly into phone */}
        {ITEMS.map((item, i) => {
          if (f < item.dropAt) return null;
          const dp = at(f, item.dropAt, 12, ease.back);
          const fp = at(f, item.flyAt, 18, ease.inOut);
          const x = mix(fp, item.landX, 680);
          const y = mix(fp, mix(dp, -260, item.landY), 760);
          const sc = mix(fp, mix(dp, 1.15, 1.0), 0.12);
          const op = fp > 0.85 ? Math.max(0, 1 - (fp - 0.85) / 0.15) : 1;
          return (
            <Prop
              key={item.name}
              name={item.name}
              width={item.w}
              style={{
                left: x,
                top: y,
                zIndex: 36 + i,
                opacity: op,
                transform: `scale(${sc}) rotate(${mix(fp, item.rot, 24)}deg)`,
                filter: 'drop-shadow(0 18px 26px rgba(0,0,0,0.34))',
              }}
            />
          );
        })}
      </AbsoluteFill>

      <YellowStrip
        text="DAGDAG BENTA"
        fontSize={36}
        rotate={-2.2}
        delay={2}
        style={{ left: 60, top: 234 }}
      />
    </AbsoluteFill>
  );
};

