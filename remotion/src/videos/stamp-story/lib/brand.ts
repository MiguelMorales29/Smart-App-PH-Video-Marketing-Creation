export const BRAND = {
  teal: '#0F766E',
  tealLight: '#14B8A6',
  tealDark: '#0A4F4A',
  amber: '#F59E0B',
  amberLight: '#FCD34D',
  dark: '#0B1315',
  surface: '#132024',
  surfaceAlt: '#1B2D33',
  text: '#F8FAFC',
  textMuted: '#CBD5E1',
  cream: '#FFF7E6',
  creamPaper: '#F6EBD4',
  creamLine: '#D9CBB0',
  sepiaBg: '#2A2117',
  sepiaMid: '#6E5A43',
  sepiaLight: '#D8C5A5',
  /** Stamp ink red — strictly for stamp ink impressions only. */
  stampRed: '#C8102E',
} as const;

export const VIDEO = {
  width: 1080,
  height: 1920,
  fps: 30,
  fallbackDurationFrames: 2790, // 93 s @ 30 fps
  maxDurationFrames: 3600, // hard max 120 s @ 30 fps
} as const;

