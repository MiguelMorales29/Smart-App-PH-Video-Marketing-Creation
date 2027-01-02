// Shot 18 (61.96 - 65.88s, f1859-1976, dur=117): "Every order, may stamp. Pag napuno, may free tube ice."
// Big clean paper 10-stamp card (NO dots!), stamper hits in rhythm filling 1..10, product-ice drops boldly with rectangular paper confetti.
import React from 'react';
import { AbsoluteFill, useCurrentFrame } from 'remotion';
import { Droplets, Check } from 'lucide-react';
import { at, ease, live, mix } from '../../../kit/motion';
import { Prop } from '../components/KitV3';
import { SurfaceGround, V3_FONT_EXP, WarmWall, YellowStrip } from '../components/StageV3';

const CONFETTI = Array.from({ length: 24 }).map((_, i) => ({
  x: 110 + ((i * 89) % 860),
  vx: ((i % 7) - 3) * 18,
  delay: 72 + (i % 6) * 2,
  rot: (i * 47) % 360,
  color: i % 4 === 0 ? '#FFD60A' : i % 4 === 1 ? '#0C72C4' : i % 4 === 2 ? '#FFFFFF' : '#E8431E',
  w: 16 + (i % 3) * 8,
  h: 10 + (i % 2) * 8,
}));

export const Shot18: React.FC = () => {
  const f = useCurrentFrame();
  // Rhythm: stamps 1..7 pre-filled rapidly -> 8 (f4), 9 (f20), 10 (f35 -> "may stamp" / "Pag napuno")
  // "free tube ice" = 64.4-65.3s -> local 73-100
  const filledCount = Math.min(10, f < 4 ? 7 : f < 20 ? 8 : f < 35 ? 9 : 10);
  const stampHit = (t: number) => (f >= t && f <= t + 9 ? Math.sin(((f - t) / 9) * Math.PI) : 0);
  const slam = Math.max(stampHit(4), stampHit(20), stampHit(35));
  const iceP = at(f, 70, 14, ease.back);
  const camP = at(f, 0, 117, ease.inOut);
  const idle = live(f, { drift: 4, push: 0, roll: 0.2, seed: 181 });

  return (
    <AbsoluteFill style={{ overflow: 'hidden', background: '#16409B' }}>
      <AbsoluteFill style={{ transform: `scale(${mix(camP, 1.0, 1.05)}) translate3d(${idle.x}px, ${idle.y}px, 0)` }}>
        <WarmWall tone="blue" />
        <SurfaceGround kind="wood-counter" top={1425} zIndex={18} />

        {/* Big clean paper 10-stamp card (zero dots!) */}
        <div
          style={{
            position: 'absolute',
            left: 84,
            top: 390,
            width: 912,
            height: 600,
            zIndex: 28,
            background: '#FFFDF7',
            borderRadius: 34,
            padding: '38px 44px',
            boxSizing: 'border-box',
            border: '8px solid #0C72C4',
            boxShadow: '0 26px 56px rgba(0,0,0,0.42)',
            transform: `rotate(-1.8deg) translateY(${slam * 12}px)`,
          }}
        >
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 28 }}>
            <div>
              <div style={{ fontFamily: V3_FONT_EXP, fontWeight: 900, fontSize: 34, color: '#0B1324' }}>
                SUKI STAMP CARD
              </div>
              <div style={{ fontFamily: 'Inter Variable, sans-serif', fontWeight: 800, fontSize: 24, color: '#0C72C4', marginTop: 4 }}>
                10 STAMPS = FREE TUBE ICE
              </div>
            </div>
            <div style={{ fontFamily: V3_FONT_EXP, fontWeight: 900, fontSize: 40, color: '#0C72C4' }}>
              {filledCount}/10
            </div>
          </div>

          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(5, 1fr)', gap: 22 }}>
            {Array.from({ length: 10 }).map((_, i) => {
              const filled = i < filledCount;
              const isNew = (i === 7 && f >= 4 && f < 16) || (i === 8 && f >= 20 && f < 32) || (i === 9 && f >= 35 && f < 49);
              return (
                <div
                  key={i}
                  style={{
                    height: 152,
                    borderRadius: 24,
                    background: filled ? (i === 9 ? '#FFD60A' : '#0C72C4') : '#EEF5FC',
                    border: filled ? '4px solid #0B1324' : '4px dashed #93B5D9',
                    display: 'flex',
                    flexDirection: 'column',
                    alignItems: 'center',
                    justifyContent: 'center',
                    gap: 6,
                    transform: isNew ? `scale(${1 + slam * 0.2})` : 'scale(1)',
                  }}
                >
                  {filled ? (
                    i === 9 ? (
                      <Check size={58} color="#0B1324" strokeWidth={4} />
                    ) : (
                      <Droplets size={52} color="#FFFFFF" strokeWidth={2.4} />
                    )
                  ) : (
                    <span style={{ fontFamily: V3_FONT_EXP, fontWeight: 900, fontSize: 32, color: '#64748B' }}>
                      {i + 1}
                    </span>
                  )}
                  <span style={{ fontFamily: 'Inter Variable, sans-serif', fontWeight: 800, fontSize: 16, color: filled ? (i === 9 ? '#0B1324' : '#FFFFFF') : '#64748B' }}>
                    {i === 9 ? 'FREE!' : `#${i + 1}`}
                  </span>
                </div>
              );
            })}
          </div>
        </div>

        {/* Stamper hits in rhythm onto the last row */}
        {f < 72 && (
          <Prop
            name="stamper"
            width={255}
            style={{
              left: f < 20 ? 375 : f < 35 ? 555 : 730,
              top: 560 + (1 - slam) * -170,
              zIndex: 42,
              transform: `rotate(${mix(slam, -10, 0)}deg)`,
            }}
          />
        )}

        {/* Free Tube Ice bag lands solidly on the wood counter on "free tube ice" */}
        {f >= 68 && (
          <Prop
            name="product-ice"
            width={410}
            style={{
              left: 335,
              top: mix(iceP, -360, 1015),
              zIndex: 52,
              transform: `rotate(${mix(iceP, -14, -3)}deg) scale(${mix(iceP, 0.78, 1.0)})`,
              filter: 'drop-shadow(0 24px 36px rgba(0,0,0,0.45))',
            }}
          />
        )}

        {/* Crisp rectangular paper confetti (NO dots/circles!) */}
        {f >= 72 &&
          CONFETTI.map((c, i) => {
            const t = Math.max(0, f - c.delay);
            return (
              <div
                key={i}
                style={{
                  position: 'absolute',
                  left: c.x + c.vx * (t * 0.08),
                  top: 300 + t * t * 0.4 + t * 5,
                  width: c.w + 4,
                  height: c.h + 2,
                  background: c.color,
                  transform: `rotate(${c.rot + t * 9}deg)`,
                  opacity: Math.max(0, 1 - t / 60),
                  zIndex: 60,
                  pointerEvents: 'none',
                }}
              />
            );
          })}
      </AbsoluteFill>

      <YellowStrip
        text="FREE TUBE ICE!"
        fontSize={36}
        rotate={2.1}
        delay={2}
        style={{ right: 62, top: 234 }}
      />
    </AbsoluteFill>
  );
};

