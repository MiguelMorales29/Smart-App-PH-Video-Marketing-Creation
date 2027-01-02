// Shot 01 (0.00 - 1.80s, f0-54): "May water station business ka ba?"
// Camera pushes through the open red stall toward Ate Joy while 2 gallons slide in and bump on "station".
import React from 'react';
import { AbsoluteFill, useCurrentFrame } from 'remotion';
import { at, ease, live, mix } from '../../../kit/motion';
import { Person, Prop } from '../components/KitV3';
import { StallFront, SurfaceGround, WarmWall, YellowStrip } from '../components/StageV3';

export const Shot01: React.FC = () => {
  const f = useCurrentFrame();
  const camP = at(f, 0, 54, ease.out);
  const camZoom = mix(camP, 1.0, 1.09);
  const camY = mix(camP, 18, -16);
  const idle = live(f, { drift: 4, push: 0, roll: 0.25, seed: 11 });

  // Gallons slide in from both sides and bump at f10 ("station" = 0.34s)
  const gIn = at(f, 0, 13, ease.back);
  const bump = f >= 10 && f <= 20 ? Math.sin(((f - 10) / 10) * Math.PI) * 14 : 0;
  const leftX = mix(gIn, -320, 48) - bump;
  const rightX = mix(gIn, 1120, 742) + bump;
  const ateIn = at(f, 0, 12, ease.out);

  return (
    <AbsoluteFill style={{ overflow: 'hidden', background: '#62B7F0' }}>
      <AbsoluteFill style={{ transform: `scale(${camZoom}) translate3d(${idle.x}px, ${camY + idle.y}px, 0) rotate(${idle.rotate}deg)` }}>
        <WarmWall tone="sky" />

        {/* Distant neighborhood roofline silhouette (warm, flat, zero dots) */}
        <div
          style={{
            position: 'absolute',
            left: -80,
            right: -80,
            top: 900,
            height: 400,
            display: 'flex',
            alignItems: 'flex-end',
            gap: 24,
            opacity: 0.32,
            zIndex: 4,
          }}
        >
          {[180, 250, 140, 290, 210, 170, 260, 190].map((h, i) => (
            <div
              key={i}
              style={{
                flex: 1,
                height: h,
                background: i % 2 === 0 ? '#5C88B8' : '#73A2CF',
                borderRadius: '10px 10px 0 0',
              }}
            />
          ))}
        </div>

        {/* Stall back wall — oversized so zero sky leaks behind Ate Joy */}
        <Prop
          name="stall-water-station-back"
          width={1100}
          style={{ left: -10, top: 530, zIndex: 10 }}
        />

        {/* Ate Joy waving behind counter — 610 px wide, waist hidden behind counter */}
        <Person
          name="ate-talking-wave"
          width={610}
          style={{
            left: 235,
            top: mix(ateIn, 675, 625),
            zIndex: 22,
          }}
        />

        {/* Official stall front: awning above, red counter below */}
        <StallFront
          variant="water"
          width={1140}
          left={-30}
          awningTop={365}
          counterTop={1175}
          zAwning={32}
          zCounter={36}
        />

        {/* Grounded tile counter/floor beneath stall */}
        <SurfaceGround kind="tile-counter" top={1492} zIndex={25} />

        {/* Two water gallons sliding in from both sides and bumping on "station" */}
        <Prop
          name="product-gallon"
          width={290}
          style={{
            left: leftX,
            top: 895,
            zIndex: 42,
            transform: `rotate(${mix(gIn, -18, -6) - bump * 0.35}deg)`,
          }}
        />
        <Prop
          name="product-gallon"
          width={290}
          style={{
            left: rightX,
            top: 895,
            zIndex: 42,
            transform: `rotate(${mix(gIn, 18, 6) + bump * 0.35}deg)`,
          }}
        />
      </AbsoluteFill>

      <YellowStrip
        text="MAY STATION KA?"
        fontSize={36}
        rotate={-2.2}
        delay={2}
        style={{ left: 68, top: 228 }}
      />
    </AbsoluteFill>
  );
};

