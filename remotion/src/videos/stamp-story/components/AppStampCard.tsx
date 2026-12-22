import React from 'react';
import {useCurrentFrame} from 'remotion';
import {BRAND} from '../lib/brand';
import {easeInOutCubic} from '../lib/easing';
import {FONTS} from '../lib/typography';

export interface AppStampCardProps {
  stamps: number;
  total?: number;
  shopName?: string;
  rewardLabel?: string;
  style?: React.CSSProperties;
}

/**
 * Code-drawn teaser preview matching Smart App PH loyalty card style
 * (round tiles, gift icon on final slot, "N more stamps to go", clipped shine border when ready).
 * Note: Real app captures belong in PhoneFrame (B11/B12).
 */
export const AppStampCard: React.FC<AppStampCardProps> = ({
  stamps,
  total = 10,
  shopName = "Ate Joy's Kape",
  rewardLabel = 'Free Iced Latte',
  style,
}) => {
  const frame = useCurrentFrame();
  const clamped = Math.max(0, Math.min(total, stamps));
  const remaining = Math.max(0, total - clamped);
  const ready = remaining === 0;

  // Single clipped sweep highlight along border ONLY when reward is ready (no spam glow)
  const shinePos = easeInOutCubic((frame % 48) / 48) * 160 - 30;

  return (
    <div
      style={{
        width: '100%',
        borderRadius: 34,
        backgroundColor: BRAND.surface,
        border: `4px solid ${ready ? BRAND.amber : BRAND.teal}`,
        padding: '28px 26px',
        position: 'relative',
        overflow: 'hidden', // clips shine strictly inside border radius
        boxSizing: 'border-box',
        ...style,
      }}
    >
      {ready && (
        <div
          style={{
            position: 'absolute',
            inset: 0,
            background: `linear-gradient(115deg, transparent ${shinePos - 18}%, rgba(245, 158, 11, 0.28) ${shinePos}%, transparent ${shinePos + 18}%)`,
            pointerEvents: 'none',
          }}
        />
      )}

      <div style={{position: 'relative', zIndex: 1}}>
        <div style={{display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 18}}>
          <div>
            <div style={{fontFamily: FONTS.ui, fontSize: 28, fontWeight: 700, color: BRAND.amber}}>
              SMART APP PH
            </div>
            <div style={{fontFamily: FONTS.display, fontSize: 40, fontWeight: 800, color: BRAND.text}}>
              {shopName}
            </div>
          </div>
          <div
            style={{
              backgroundColor: ready ? BRAND.amber : BRAND.teal,
              color: ready ? BRAND.dark : BRAND.text,
              fontFamily: FONTS.ui,
              fontSize: 28,
              fontWeight: 800,
              padding: '8px 18px',
              borderRadius: 999,
            }}
          >
            {clamped}/{total}
          </div>
        </div>

        {/* Round tiles */}
        <div
          style={{
            display: 'grid',
            gridTemplateColumns: 'repeat(5, 1fr)',
            gap: 14,
            marginBottom: 22,
          }}
        >
          {Array.from({length: total}).map((_, idx) => {
            const filled = idx < clamped;
            const isGift = idx === total - 1;
            return (
              <div
                key={idx}
                style={{
                  aspectRatio: '1 / 1',
                  borderRadius: '50%',
                  backgroundColor: filled
                    ? BRAND.teal
                    : isGift
                    ? 'rgba(245, 158, 11, 0.16)'
                    : BRAND.dark,
                  border: `3px solid ${
                    filled ? BRAND.tealLight : isGift ? BRAND.amber : 'rgba(248, 250, 252, 0.18)'
                  }`,
                  display: 'flex',
                  alignItems: 'center',
                  justifyContent: 'center',
                  color: filled ? BRAND.text : isGift ? BRAND.amber : BRAND.textMuted,
                  fontFamily: FONTS.ui,
                  fontSize: isGift ? 34 : 28,
                  fontWeight: 800,
                }}
              >
                {isGift ? '🎁' : filled ? '✓' : idx + 1}
              </div>
            );
          })}
        </div>

        <div
          style={{
            fontFamily: FONTS.ui,
            fontSize: 32,
            fontWeight: 800,
            color: ready ? BRAND.amber : BRAND.text,
            textAlign: 'center',
            backgroundColor: 'rgba(11, 19, 21, 0.55)',
            borderRadius: 18,
            padding: '12px 16px',
          }}
        >
          {ready ? `${rewardLabel} — READY!` : `${remaining} more stamps to go`}
        </div>
      </div>
    </div>
  );
};

