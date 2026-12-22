import React from 'react';
import {AbsoluteFill, getRemotionEnvironment} from 'remotion';
import type {SafeZoneProfile} from '../data/schema';
import {SAFE_PROFILES} from '../lib/safeZone';
import {FONTS} from '../lib/typography';

export interface SafeZoneOverlayProps {
  showSafeZone: boolean;
  profile: SafeZoneProfile;
}

/**
 * Studio-only safe-zone guide.
 * NEVER renders in a final export: gated strictly on getRemotionEnvironment().isStudio.
 */
export const SafeZoneOverlay: React.FC<SafeZoneOverlayProps> = ({showSafeZone, profile}) => {
  if (!getRemotionEnvironment().isStudio || !showSafeZone) {
    return null;
  }

  const rect = SAFE_PROFILES[profile];
  const badgeStyle: React.CSSProperties = {
    fontFamily: FONTS.ui,
    fontSize: 28,
    fontWeight: 800,
    color: '#FFFFFF',
    backgroundColor: 'rgba(220, 38, 38, 0.9)',
    padding: '6px 14px',
    borderRadius: 8,
    letterSpacing: 1.5,
  };

  return (
    <AbsoluteFill style={{pointerEvents: 'none', zIndex: 9999}}>
      {/* Top Bar danger zone */}
      <div
        style={{
          position: 'absolute',
          top: 0,
          left: 0,
          right: 0,
          height: rect.top,
          backgroundColor: 'rgba(220, 38, 38, 0.08)',
          borderBottom: '4px solid #EF4444',
          display: 'flex',
          alignItems: 'flex-end',
          justifyContent: 'center',
          paddingBottom: 12,
        }}
      >
        <span style={badgeStyle}>TOP BAR · {profile.toUpperCase()} ({rect.top}px)</span>
      </div>

      {/* Bottom Profile + Caption danger zone */}
      <div
        style={{
          position: 'absolute',
          top: rect.bottom,
          left: 0,
          right: 0,
          bottom: 0,
          backgroundColor: 'rgba(220, 38, 38, 0.08)',
          borderTop: '4px solid #EF4444',
          display: 'flex',
          alignItems: 'flex-start',
          justifyContent: 'center',
          paddingTop: 14,
        }}
      >
        <span style={badgeStyle}>PROFILE + CAPTION ({1920 - rect.bottom}px)</span>
      </div>

      {/* Left margin line */}
      <div
        style={{
          position: 'absolute',
          top: rect.top,
          bottom: 1920 - rect.bottom,
          left: rect.left,
          width: 4,
          backgroundColor: '#EF4444',
        }}
      />

      {/* Right margin line */}
      <div
        style={{
          position: 'absolute',
          top: rect.top,
          bottom: 1920 - rect.bottom,
          left: rect.right - 4,
          width: 4,
          backgroundColor: '#EF4444',
        }}
      />

      {/* Right Icon Rail hatched box */}
      <div
        style={{
          position: 'absolute',
          top: rect.iconRail.fromY,
          left: rect.iconRail.x,
          right: 0,
          bottom: 0,
          borderTop: '4px solid #EF4444',
          borderLeft: '4px solid #EF4444',
          backgroundImage:
            'repeating-linear-gradient(-45deg, rgba(239,68,68,0.28) 0px, rgba(239,68,68,0.28) 12px, rgba(239,68,68,0.06) 12px, rgba(239,68,68,0.06) 24px)',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          padding: 8,
        }}
      >
        <span
          style={{
            ...badgeStyle,
            writingMode: 'vertical-rl',
            transform: 'rotate(180deg)',
          }}
        >
          ICONS
        </span>
      </div>
    </AbsoluteFill>
  );
};

