// Shot 06 (16.12 - 19.24s, f484-577, dur=93): "Pag naubos ang tubig, scan lang, order na."
// Macro on product-jug with water draining; on "scan" (17.48s -> local 41), girl's HeldPhone swings in scanning + shop opening.
import React from 'react';
import { AbsoluteFill, useCurrentFrame } from 'remotion';
import { at, ease, live, mix } from '../../../kit/motion';
import { HeldPhone, Prop, ScreenClip } from '../components/KitV3';
import { SurfaceGround, WarmWall, YellowStrip } from '../components/StageV3';

export const Shot06: React.FC = () => {
  const f = useCurrentFrame();
  // "naubos" = 16.50s (local 11), "scan" = 17.48s (local 41), "order" = 18.40s (local 68)
  const drainP = at(f, 0, 42, ease.inOut);
  const phoneP = at(f, 34, 15, ease.back);
  const camP = at(f, 0, 93, ease.out);
  const idle = live(f, { drift: 4, push: 0, roll: 0.25, seed: 66 });

  const jugScale = mix(camP, 1.15, 0.94);

  return (
    <AbsoluteFill style={{ overflow: 'hidden', background: '#16409B' }}>
      <AbsoluteFill style={{ transform: `scale(${mix(camP, 1.06, 1.0)}) rotate(${mix(camP, -1.5, 0.8)}deg) translate3d(${idle.x}px, ${idle.y}px, 0)` }}>
        <WarmWall tone="slate" />

        {/* Kitchen table ground */}
        <SurfaceGround kind="kitchen-table" top={1425} zIndex={22} />

        {/* Macro water jug with animated emptying tint overlay + QR sticker */}
        <div
          style={{
            position: 'absolute',
            left: mix(phoneP, 190, -45),
            top: 410,
            width: 680,
            height: 1084,
            transform: `scale(${jugScale}) rotate(${mix(phoneP, 0, -6)}deg)`,
            transformOrigin: 'center bottom',
            zIndex: 28,
          }}
        >
          <Prop name="product-jug" width={680} style={{ left: 0, top: 0 }} />
          {/* Subtle draining water line animation inside the jug silhouette */}
          <div
            style={{
              position: 'absolute',
              left: 118,
              top: mix(drainP, 330, 810),
              width: 444,
              height: 10,
              borderRadius: 99,
              background: 'rgba(205,244,255,0.85)',
              boxShadow: '0 0 18px rgba(120,220,255,0.8)',
              opacity: f < 55 ? 0.9 : 0.2,
            }}
          />
          <Prop
            name="qr-sticker-with-web-link"
            width={250}
            style={{ left: 215, top: 430, transform: 'rotate(-2deg)' }}
          />
        </div>

        {/* "or visit aqualinis.webserbisyo.com" paper strip — clear of phone & caption */}
        <Prop
          name="or-visit-web-link-strip"
          width={580}
          style={{
            left: 250,
            top: 1205,
            zIndex: 35,
            opacity: mix(at(f, 6, 10, ease.out), 0, 1) * mix(at(f, 28, 12, ease.in), 1, 0),
            transform: 'rotate(-1.8deg)',
          }}
        />

        {/* Girl's HeldPhone swings in front scanning -> shop opens -> "5-Gallon Refill added" */}
        {f >= 28 && (
          <HeldPhone
            width={580}
            tiltX={5}
            tiltY={mix(phoneP, 26, 11)}
            tiltZ={mix(phoneP, 12, 3)}
            hold={{ who: 'girl', thumb: 'right' }}
            style={{
              left: mix(phoneP, 1180, 330),
              top: mix(phoneP, 420, 290),
              zIndex: 40,
            }}
          >
            <ScreenClip clip="screens/customer-scan-then-shop-opens.mp4" from={28} speed={1.15} />
          </HeldPhone>
        )}

        <Prop
          name="label-customer"
          width={295}
          style={{
            left: 68,
            top: 392,
            zIndex: 58,
            opacity: mix(at(f, 40, 10, ease.out), 0, 1),
            transform: 'rotate(-2.5deg)',
          }}
        />
      </AbsoluteFill>

      <YellowStrip
        text="SCAN LANG!"
        fontSize={38}
        rotate={-2.1}
        delay={2}
        style={{ left: 68, top: 238 }}
      />
    </AbsoluteFill>
  );
};

