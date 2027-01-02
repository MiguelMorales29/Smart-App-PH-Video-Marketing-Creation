// Shot 13 (41.04 - 44.30s, f1231-1329, dur=98): "On the way na ang delivery? Makikita rin 'yan ng customers mo."
// Sunny street: Kuya rides RIGHT -> LEFT; on "Makikita" (42.62s -> local 47), customer's tilted 3D phone glides in with 09-order-on-the-way.jpg.
import React from 'react';
import { AbsoluteFill, Img, useCurrentFrame } from 'remotion';
import { at, ease, live, mix } from '../../../kit/motion';
import { ASSET } from '../components/Chrome';
import { HeldPhone, Person, Prop } from '../components/KitV3';
import { SurfaceGround, WarmWall, YellowStrip } from '../components/StageV3';

export const Shot13: React.FC = () => {
  const f = useCurrentFrame();
  // Kuya rides continuously across the asphalt RIGHT -> LEFT
  const rideP = at(f, 0, 98, ease.out);
  const kuyaX = mix(rideP, 620, -140);
  const roadScroll = f * 16;
  const phoneP = at(f, 40, 16, ease.back); // "Makikita" = 42.62s -> local 47
  const idle = live(f, { drift: 4, push: 0, roll: 0.2, seed: 131 });
  const bounce = Math.sin(f * 0.65) * 6;

  return (
    <AbsoluteFill style={{ overflow: 'hidden', background: '#62B7F0' }}>
      <AbsoluteFill style={{ transform: `translate3d(${idle.x}px, ${idle.y}px, 0) scale(${mix(rideP, 1.02, 1.06)})` }}>
        <WarmWall tone="sky" />

        {/* Distant neighborhood parallax buildings sliding right as camera rides left */}
        <div
          style={{
            position: 'absolute',
            left: -600 + ((f * 6) % 420),
            top: 820,
            width: 2400,
            height: 480,
            display: 'flex',
            alignItems: 'flex-end',
            gap: 28,
            zIndex: 8,
            opacity: 0.65,
          }}
        >
          {[220, 320, 190, 370, 260, 210, 340, 240, 300, 180, 360, 250].map((h, i) => (
            <div
              key={i}
              style={{
                width: 170,
                height: h,
                background: i % 3 === 0 ? '#E8C59A' : i % 3 === 1 ? '#C7D8E8' : '#D9B08C',
                borderRadius: '14px 14px 0 0',
                flexShrink: 0,
                borderTop: `12px solid ${i % 2 === 0 ? '#B84B32' : '#255AA8'}`,
              }}
            />
          ))}
        </div>

        {/* Moving asphalt street */}
        <SurfaceGround kind="asphalt" top={1240} scrollX={roadScroll} zIndex={18} />

        {/* Kuya riding his red delivery motorcycle RIGHT -> LEFT */}
        <Person
          name="kuya-motorcycle-riding-left"
          width={680}
          style={{
            left: kuyaX,
            top: 675 + bounce,
            zIndex: 28,
          }}
        />

        {/* Customer's tilted 3D phone glides in on "Makikita" showing REAL delivery screenshot */}
        {f >= 36 && (
          <>
            <HeldPhone
              width={530}
              hold={null}
              tiltX={5}
              tiltY={mix(phoneP, -24, -10)}
              tiltZ={mix(phoneP, 8, 2)}
              screenStatusBar={{ bg: '#FFFFFF', dark: true, time: '11:52' }}
              style={{
                left: mix(phoneP, 1140, 485),
                top: 310,
                zIndex: 38,
              }}
            >
              <div style={{ width: '100%', height: '100%', overflow: 'hidden', position: 'relative', background: '#FFFFFF' }}>
                <Img
                  src={ASSET('customer/09-order-on-the-way.jpg')}
                  style={{
                    width: '100%',
                    height: '100%',
                    objectFit: 'cover',
                    objectPosition: 'top',
                    transform: `scale(${mix(at(f, 40, 58, ease.out), 1.0, 1.08)}) translateY(${mix(at(f, 40, 58, ease.out), 0, -24)}px)`,
                  }}
                />
                {/* Subtle animated status pulse ring around the pink delivery scooter icon (clear of address text!) */}
                <div
                  style={{
                    position: 'absolute',
                    left: '14%',
                    top: '15%',
                    width: 88,
                    height: 88,
                    marginLeft: -44,
                    marginTop: -44,
                    borderRadius: '50%',
                    border: '5px solid #0C72C4',
                    opacity: 0.25 + 0.55 * Math.abs(Math.sin(f * 0.22)),
                    transform: `scale(${0.65 + 0.65 * ((f % 24) / 24)})`,
                    pointerEvents: 'none',
                  }}
                />
              </div>
            </HeldPhone>
            <Prop
              name="label-customer"
              width={265}
              style={{
                left: mix(phoneP, 1160, 725),
                top: 232,
                zIndex: 55,
                transform: 'rotate(2.2deg)',
              }}
            />
          </>
        )}
      </AbsoluteFill>

      <YellowStrip
        text="ON THE WAY!"
        fontSize={38}
        rotate={-2.2}
        delay={2}
        style={{ left: 64, top: 232 }}
      />
    </AbsoluteFill>
  );
};

