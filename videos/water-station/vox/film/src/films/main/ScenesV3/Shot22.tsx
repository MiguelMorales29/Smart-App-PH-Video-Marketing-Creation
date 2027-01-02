// Shot 22 (77.92 - 82.24s, f2338-2467, dur=129): "I-comment ang SMART APP o i-message kami, at ipapakita namin kung paano."
// Big crisp unbranded comment bar: SMART APP types letter-by-letter (78.5s -> 79.3s = local 17 -> 41), live products scroll behind.
import React from 'react';
import { AbsoluteFill, useCurrentFrame } from 'remotion';
import { Send } from 'lucide-react';
import { at, ease, live, mix } from '../../../kit/motion';
import { HeldPhone, ScreenClip } from '../components/KitV3';
import { SurfaceGround, V3_FONT_EXP, WarmWall, YellowStrip } from '../components/StageV3';

const TARGET = 'SMART APP';

export const Shot22: React.FC = () => {
  const f = useCurrentFrame();
  // Letter-by-letter typing from 78.50s (local 17) to 79.30s (local 41)
  const typeP = Math.max(0, Math.min(1, (f - 17) / 24));
  const chars = Math.min(TARGET.length, Math.floor(typeP * TARGET.length + 0.1));
  const typed = TARGET.slice(0, chars);
  const doneTyping = f >= 42;
  const cursorOn = !doneTyping && Math.floor(f / 6) % 2 === 0;
  const sendPop = f >= 43 && f <= 53 ? Math.sin(((f - 43) / 10) * Math.PI) * 0.14 : 0;
  const subP = at(f, 74, 14, ease.back); // "ipapakita" = 80.54s -> local 79
  const camP = at(f, 0, 129, ease.inOut);
  const idle = live(f, { drift: 4, push: 0, roll: 0.18, seed: 221 });

  return (
    <AbsoluteFill style={{ overflow: 'hidden', background: '#B8381A' }}>
      <AbsoluteFill style={{ transform: `scale(${mix(camP, 1.0, 1.05)}) translate3d(${idle.x}px, ${idle.y}px, 0)` }}>
        <WarmWall tone="red" />
        <SurfaceGround kind="wood-counter" top={1450} zIndex={22} />

        {/* Live tilted product scroll moving in depth behind */}
        <HeldPhone
          width={560}
          hold={null}
          tiltX={6}
          tiltY={-12}
          tiltZ={-4}
          style={{ left: 260, top: 325, zIndex: 26, opacity: 0.88 }}
        >
          <ScreenClip clip="recordings/REAL-customer-products-scroll.mp4" from={0} speed={0.85} loop />
        </HeldPhone>

        {/* Big unbranded comment bar */}
        <div
          style={{
            position: 'absolute',
            left: 72,
            top: 720,
            width: 936,
            zIndex: 52,
            background: '#FFFFFF',
            borderRadius: 999,
            padding: '22px 26px 22px 44px',
            boxSizing: 'border-box',
            border: '7px solid #0B1324',
            boxShadow: '0 26px 56px rgba(0,0,0,0.48)',
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'space-between',
            transform: `scale(${mix(at(f, 0, 10, ease.back), 0.78, 1)})`,
          }}
        >
          <div
            style={{
              fontFamily: V3_FONT_EXP,
              fontWeight: 900,
              fontSize: 64,
              letterSpacing: '0.02em',
              color: chars > 0 ? '#0B1324' : '#94A3B8',
              display: 'flex',
              alignItems: 'center',
              minHeight: 74,
            }}
          >
            {chars > 0 ? typed : 'Comment...'}
            {cursorOn && (
              <span
                style={{
                  display: 'inline-block',
                  width: 8,
                  height: 62,
                  background: '#0C72C4',
                  marginLeft: 8,
                }}
              />
            )}
          </div>
          <div
            style={{
              width: 96,
              height: 96,
              borderRadius: '50%',
              background: doneTyping ? '#0C72C4' : '#E2E8F0',
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              flexShrink: 0,
              transform: `scale(${1 + sendPop})`,
            }}
          >
            <Send size={44} color={doneTyping ? '#FFFFFF' : '#64748B'} strokeWidth={2.6} />
          </div>
        </div>

        {/* Sub-line on "at ipapakita namin kung paano" */}
        {f >= 72 && (
          <div
            style={{
              position: 'absolute',
              left: 0,
              right: 0,
              top: 900,
              display: 'flex',
              justifyContent: 'center',
              zIndex: 54,
              transform: `scale(${mix(subP, 0.7, 1)})`,
            }}
          >
            <div
              style={{
                background: '#FFD60A',
                color: '#0B1324',
                border: '6px solid #0B1324',
                borderRadius: 24,
                padding: '16px 38px',
                fontFamily: V3_FONT_EXP,
                fontWeight: 900,
                fontSize: 38,
                boxShadow: '0 18px 38px rgba(0,0,0,0.42)',
              }}
            >
              I-DM NAMIN ANG DEMO
            </div>
          </div>
        )}
      </AbsoluteFill>

      <YellowStrip
        text="COMMENT BELOW"
        fontSize={38}
        rotate={-1.5}
        delay={2}
        style={{ left: 225, top: 224 }}
      />
    </AbsoluteFill>
  );
};

