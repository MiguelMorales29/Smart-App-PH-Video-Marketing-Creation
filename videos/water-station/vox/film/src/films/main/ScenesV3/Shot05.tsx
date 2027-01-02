// Shot 05 (12.94 - 16.12s, f388-484, dur=96): "I-print mo ang QR mo, at idikit sa bawat galon."
// Beat A (f0-43): QR poster rises out of printer. Beat B (f43-96): 3 gallons in a row, QR stickers slap on sequentially.
import React from 'react';
import { AbsoluteFill, useCurrentFrame } from 'remotion';
import { at, ease, live, mix } from '../../../kit/motion';
import { Prop } from '../components/KitV3';
import { SurfaceGround, WarmWall, YellowStrip } from '../components/StageV3';

export const Shot05: React.FC = () => {
  const f = useCurrentFrame();
  const isBeatB = f >= 43; // "at idikit" = 14.38s -> local 43
  const idle = live(f, { drift: 4, push: 0, roll: 0.2, seed: 55 });

  // Beat A: poster prints upward out of printer slot
  const printP = at(f, 2, 34, ease.out);
  const camZoomA = mix(at(f, 0, 43, ease.out), 1.0, 1.07);

  // Beat B: 3 gallons + sequential sticker slaps (f54, f65, f76)
  const truckX = mix(at(f, 43, 53, ease.inOut), 36, -32);
  const stickerProgress = (start: number) => at(f, start, 9, ease.back);

  return (
    <AbsoluteFill style={{ overflow: 'hidden', background: '#F0E1C6' }}>
      <WarmWall tone="cream" />

      {!isBeatB ? (
        <AbsoluteFill style={{ transform: `scale(${camZoomA}) translate3d(${idle.x}px, ${idle.y}px, 0)` }}>
          <SurfaceGround kind="desk" top={1220} zIndex={18} />

          {/* Printer back slot */}
          <Prop name="printer-back" width={720} style={{ left: 180, top: 960, zIndex: 20 }} />

          {/* QR poster rising out of the slot (clipped cleanly at slot bottom!) */}
          <div
            style={{
              position: 'absolute',
              left: 265,
              top: 340,
              width: 550,
              height: 700,
              overflow: 'hidden',
              zIndex: 26,
            }}
          >
            <Prop
              name="qr-poster-print"
              width={550}
              style={{
                left: 0,
                top: mix(printP, 680, 18),
              }}
            />
          </div>

          {/* Printer front body */}
          <Prop name="printer-front" width={850} style={{ left: 115, top: 1030, zIndex: 34 }} />
        </AbsoluteFill>
      ) : (
        <AbsoluteFill style={{ transform: `translate3d(${truckX + idle.x}px, ${idle.y}px, 0)` }}>
          <SurfaceGround kind="wood-counter" top={1255} zIndex={18} />

          {[
            { x: 10, top: 615, w: 350, rot: -4, start: 51 },
            { x: 355, top: 575, w: 375, rot: 1, start: 62 },
            { x: 715, top: 615, w: 350, rot: 4, start: 73 },
          ].map((g, i) => {
            const gIn = at(f, 43 + i * 3, 10, ease.back);
            const sp = stickerProgress(g.start);
            return (
              <div
                key={i}
                style={{
                  position: 'absolute',
                  left: g.x,
                  top: mix(gIn, g.top + 180, g.top),
                  width: g.w,
                  height: Math.round(g.w * 1.76),
                  zIndex: i === 1 ? 30 : 26,
                  transform: `rotate(${g.rot}deg)`,
                }}
              >
                <Prop name="product-gallon" width={g.w} style={{ left: 0, top: 0 }} />
                {/* QR sticker slaps onto each gallon */}
                {f >= g.start && (
                  <Prop
                    name="qr-sticker-with-web-link"
                    width={Math.round(g.w * 0.62)}
                    style={{
                      left: Math.round(g.w * 0.19),
                      top: Math.round(g.w * 0.72),
                      transform: `scale(${mix(sp, 1.85, 1.0)}) rotate(${mix(sp, -14, -2 + i * 2)}deg)`,
                      opacity: Math.min(1, sp * 2),
                    }}
                  />
                )}
              </div>
            );
          })}
        </AbsoluteFill>
      )}

      <YellowStrip
        text="PRINT & DIKIT"
        fontSize={38}
        rotate={2.2}
        delay={2}
        style={{ right: 64, top: 238 }}
      />
    </AbsoluteFill>
  );
};

