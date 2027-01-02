// Shot 23 (82.24 - 89.00s, f2467-2670, dur=203): "May 7 days Free Trial, para makita mo muna ang website at app mo bago ka magbayad."
// Free trial badge slams in top-left, Ate Joy points right at the live looping shop phone, SMART APP comment bar returns & holds alive to frame 2670.
import React from 'react';
import { AbsoluteFill, useCurrentFrame } from 'remotion';
import { Send } from 'lucide-react';
import { at, ease, live, mix } from '../../../kit/motion';
import { HeldPhone, Person, Prop, ScreenClip } from '../components/KitV3';
import { SurfaceGround, V3_FONT_EXP, WarmWall } from '../components/StageV3';

export const Shot23: React.FC = () => {
  const f = useCurrentFrame();
  // "7 days Free Trial" = 82.52s (local 8)
  const badgeP = at(f, 6, 14, ease.back);
  const ctaP = at(f, 108, 16, ease.back); // returns at ~85.8s and holds to 89.0s
  const idle = live(f, { drift: 4, push: 0.004, roll: 0.18, seed: 231 });
  const badgePulse = 1 + Math.sin(f * 0.12) * 0.025;

  return (
    <AbsoluteFill style={{ overflow: 'hidden', background: '#16409B' }}>
      <AbsoluteFill style={{ transform: `${idle.transform}` }}>
        <WarmWall tone="blue" />

        {/* Ate Joy pointing RIGHT — 660px wide, waist hidden behind wood counter */}
        <Person
          name="ate-thumb-to-right"
          width={660}
          style={{ left: -52, top: 668, zIndex: 22 }}
        />

        <SurfaceGround kind="wood-counter" top={1450} zIndex={38} />

        {/* Tilted glossy phone looping the live shop continuously until frame 2670 */}
        <HeldPhone
          width={560}
          hold={null}
          tiltX={5}
          tiltY={-11}
          tiltZ={2}
          style={{ left: 455, top: 280, zIndex: 30 }}
        >
          <ScreenClip clip="screens/customer-full-shop-scroll.mp4" from={0} speed={0.95} loop />
        </HeldPhone>

        {/* Official 7 DAYS FREE TRIAL scalloped badge */}
        <Prop
          name="free-trial-badge"
          width={345}
          style={{
            left: 52,
            top: 238,
            zIndex: 55,
            transform: `scale(${mix(badgeP, 0.3, 1.0) * badgePulse}) rotate(-8deg)`,
            filter: 'drop-shadow(0 20px 38px rgba(0,0,0,0.44))',
          }}
        />

        {/* Returning SMART APP comment bar holding cleanly to the end */}
        {f >= 106 && (
          <div
            style={{
              position: 'absolute',
              left: 82,
              top: 1140,
              width: 800,
              zIndex: 62,
              background: '#FFFFFF',
              borderRadius: 999,
              padding: '16px 20px 16px 36px',
              boxSizing: 'border-box',
              border: '6px solid #FFD60A',
              boxShadow: '0 22px 46px rgba(0,0,0,0.48)',
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'space-between',
              transform: `scale(${mix(ctaP, 0.65, 1)}) translateY(${mix(ctaP, 40, 0)}px)`,
            }}
          >
            <div>
              <div style={{ fontFamily: V3_FONT_EXP, fontWeight: 900, fontSize: 44, color: '#0B1324', lineHeight: 1.05 }}>
                SMART APP
              </div>
              <div style={{ fontFamily: 'Inter Variable, sans-serif', fontWeight: 800, fontSize: 22, color: '#0C72C4', marginTop: 2 }}>
                7 days Free Trial · ₱399/month
              </div>
            </div>
            <div
              style={{
                width: 78,
                height: 78,
                borderRadius: '50%',
                background: '#0C72C4',
                display: 'flex',
                alignItems: 'center',
                justifyContent: 'center',
                flexShrink: 0,
              }}
            >
              <Send size={36} color="#FFFFFF" strokeWidth={2.6} />
            </div>
          </div>
        )}
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

