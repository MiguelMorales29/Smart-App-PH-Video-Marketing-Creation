import {z} from 'zod';

export const speakerSchema = z.enum(['narrator', 'bea', 'joy']);
export type Speaker = z.infer<typeof speakerSchema>;

export const wordTimingSchema = z.object({
  w: z.string(),
  start: z.number().nonnegative(),
  end: z.number().nonnegative(),
});
export type WordTiming = z.infer<typeof wordTimingSchema>;

export const lineTimingSchema = z.object({
  id: z.string(),
  speaker: speakerSchema,
  text: z.string(),
  start: z.number().nonnegative(),
  end: z.number().nonnegative(),
  words: z.array(wordTimingSchema),
});
export type LineTiming = z.infer<typeof lineTimingSchema>;

export const sfxHitSchema = z.object({
  name: z.string(),
  at: z.number().nonnegative(),
  volume: z.number().min(0).max(1.5).optional(),
});
export type SfxHit = z.infer<typeof sfxHitSchema>;

export const transitionTypeSchema = z.enum([
  'hardCut',
  'tornPaperWipe',
  'whipPan',
  'punchZoom',
  'inkSplatReveal',
  'rewindWipe',
  'flashFrame',
  'matchCut',
]);
export type TransitionType = z.infer<typeof transitionTypeSchema>;

export const beatTimingSchema = z.object({
  id: z.string(),
  start: z.number().nonnegative(),
  end: z.number().nonnegative(),
  scene: z.string(),
  transitionIn: transitionTypeSchema,
  sfx: z.array(sfxHitSchema),
});
export type BeatTiming = z.infer<typeof beatTimingSchema>;

export const timingsSchema = z.object({
  fps: z.number().positive(),
  audio: z.object({
    vo: z.string().nullable(),
    music: z.string().nullable(),
  }),
  lines: z.array(lineTimingSchema),
  beats: z.array(beatTimingSchema),
});
export type StampStoryTimings = z.infer<typeof timingsSchema>;

export const safeZoneProfileSchema = z.enum(['facebook', 'tiktok', 'shorts']);
export type SafeZoneProfile = z.infer<typeof safeZoneProfileSchema>;

export const stampStoryPropsSchema = z.object({
  showSafeZone: z.boolean(),
  profile: safeZoneProfileSchema,
  timings: timingsSchema,
});
export type StampStoryProps = z.infer<typeof stampStoryPropsSchema>;

