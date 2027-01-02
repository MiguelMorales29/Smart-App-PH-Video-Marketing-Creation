// Shot 11 (35.06 - 38.28s, f1052-1148, dur=96): "Diretso sa 'yo ang bayad, at ise-send lang nila ang receipt."
// Split screen: Customer phone sends receipt photo -> coin arcs on "bayad" -> receipt flies right into Owner phone -> "Payment approved".
import React from 'react';
import { AbsoluteFill, useCurrentFrame } from 'remotion';
import { CheckCircle2 } from 'lucide-react';
import { at, ease, live, mix } from '../../../kit/motion';
import { HeldPhone, Prop, ScreenClip } from '../components/KitV3';
import { SurfaceGround, V3_FONT_EXP, WarmWall, YellowStrip } from '../components/StageV3';

export const Shot11: React.FC = () => {
  const f = useCurrentFrame();
  // "bayad" = 35.98s (local 27), "ise-send" = 36.72s (local 50), "receipt" = 37.72s (local 80)
  const coinP = at(f, 20, 26, ease.inOut);
  const rcptP = at(f, 44, 30, ease.inOut);
  const approvedP = at(f, 70, 12, ease.back);
  const camX = mix(at(f, 0, 96, ease.inOut), 22, -22);
  const idle = live(f, { drift: 4, push: 0, roll: 0.18, seed: 111 });

  return (
    <AbsoluteFill style={{ overflow: 'hidden', background: '#16409B' }}>
      <AbsoluteFill style={{ transform: `translate3d(${camX + idle.x}px, ${idle.y}px, 0) scale(${mix(at(f, 0, 96, ease.out), 1.03, 1.0)})` }}>
        <WarmWall tone="blue" />
        <SurfaceGround kind="navy-plinth" top={1450} zIndex={22} />

        {/* Left: Customer phone */}
        <HeldPhone
          width={450}
          hold={null}
          tiltX={5}
          tiltY={13}
          tiltZ={-2.5}
          style={{ left: 32, top: 410, zIndex: 30 }}
        >
          <ScreenClip clip="recordings/REAL-customer-send-receipt-photo.mp4" from={0} speed={2.2} />
        </HeldPhone>
        <Prop name="label-customer" width={260} style={{ left: 105, top: 328, zIndex: 48, transform: 'rotate(-2deg)' }} />

        {/* Right: Owner phone */}
        <HeldPhone
          width={450}
          hold={null}
          tiltX={5}
          tiltY={-13}
          tiltZ={2.5}
          style={{ left: 598, top: 410, zIndex: 30 }}
        >
          <ScreenClip clip="recordings/REAL-owner-check-payment-photo.mp4" from={0} skip={35} speed={2.4} />
        </HeldPhone>
        <Prop name="label-owner" width={245} style={{ left: 695, top: 328, zIndex: 48, transform: 'rotate(2deg)' }} />

        {/* Peso coin arcs cleanly ABOVE receipt cards left -> right on "bayad" */}
        {f >= 18 && f <= 54 && (
          <Prop
            name="coin-peso"
            width={155}
            style={{
              left: mix(coinP, 195, 740),
              top: 515 - Math.sin(coinP * Math.PI) * 165,
              zIndex: 55,
              transform: `rotate(${mix(coinP, -25, 25)}deg) scale(${0.85 + Math.sin(coinP * Math.PI) * 0.25})`,
            }}
          />
        )}

        {/* Receipt-280 flies left -> right across the gap */}
        {f >= 42 && (
          <Prop
            name="receipt-280"
            width={255}
            style={{
              left: mix(rcptP, 175, 670),
              top: 820 - Math.sin(rcptP * Math.PI) * 110,
              zIndex: 58,
              transform: `rotate(${mix(rcptP, -12, 8)}deg) scale(${mix(rcptP, 0.9, 1.05)})`,
              opacity: rcptP > 0.92 ? mix(at(f, 70, 8, ease.out), 1, 0.25) : 1,
            }}
          />
        )}

        {/* Payment approved badge */}
        {f >= 68 && (
          <div
            style={{
              position: 'absolute',
              left: 330,
              top: 1185,
              zIndex: 66,
              background: '#16A34A',
              color: '#FFFFFF',
              border: '5px solid #FFFFFF',
              borderRadius: 999,
              padding: '14px 28px',
              display: 'flex',
              alignItems: 'center',
              gap: 12,
              fontFamily: V3_FONT_EXP,
              fontWeight: 900,
              fontSize: 30,
              boxShadow: '0 18px 36px rgba(0,0,0,0.44)',
              transform: `scale(${mix(approvedP, 0.35, 1)}) rotate(-1.5deg)`,
            }}
          >
            <CheckCircle2 size={34} color="#FFFFFF" strokeWidth={2.8} />
            Payment approved
          </div>
        )}
      </AbsoluteFill>

      <YellowStrip
        text="DIRETSO SA 'YO"
        fontSize={36}
        rotate={-1.6}
        delay={2}
        style={{ left: 255, top: 226 }}
      />
    </AbsoluteFill>
  );
};

