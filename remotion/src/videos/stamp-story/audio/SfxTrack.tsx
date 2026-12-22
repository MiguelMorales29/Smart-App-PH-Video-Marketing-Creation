import React from 'react';
import {Audio, Sequence, staticFile} from 'remotion';
import {hasAsset} from '../data/availableAssets';
import type {StampStoryTimings} from '../data/schema';
import {clampedProgress, easeInOutCubic} from '../lib/easing';

export interface SfxTrackProps {
  timings: StampStoryTimings;
}

const DEFAULT_SFX_VOLUME: Record<string, number> = {
  stamp: 0.48,
  tear: 0.42,
  whoosh: 0.34,
  zoom: 0.32,
  tick: 0.30,
  count: 0.36,
  ding: 0.45,
  pop: 0.38,
  typing: 0.34,
};

/**
 * Places one Remotion <Audio> per `beats[].sfx` hit from `public/stamp-story/sfx/`.
 * Audio levels:
 * - VO volume = 1.0
 * - Music = 0.12 under speech, 0.30 in gaps, with 6-frame eased ramps.
 * Skips missing audio files safely via `hasAsset()` so Studio previews with no audio.
 */
export const SfxTrack: React.FC<SfxTrackProps> = ({timings}) => {
  const {fps, audio, beats, lines} = timings;

  const musicVolumeAt = (frame: number): number => {
    const nowSec = frame / fps;
    const underSpeech = lines.some((l) => nowSec >= l.start - 0.1 && nowSec <= l.end + 0.15);

    // Smooth 6-frame eased ramp around line boundaries
    const rampFrames = 6;
    let speechWeight = underSpeech ? 1 : 0;
    for (const l of lines) {
      const startF = Math.round(l.start * fps);
      const endF = Math.round(l.end * fps);
      if (frame >= startF - rampFrames && frame <= startF) {
        const t = easeInOutCubic(clampedProgress(frame, startF - rampFrames, rampFrames));
        speechWeight = Math.max(speechWeight, t);
      } else if (frame >= endF && frame <= endF + rampFrames) {
        const t = 1 - easeInOutCubic(clampedProgress(frame, endF, rampFrames));
        speechWeight = Math.max(speechWeight, t);
      }
    }
    return 0.3 - 0.18 * speechWeight; // 0.30 in gaps -> 0.12 under speech
  };

  return (
    <>
      {/* Narration + dialogue VO (volume 1.0) */}
      {audio.vo && hasAsset(`audio/${audio.vo}`) && (
        <Audio src={staticFile(`stamp-story/audio/${audio.vo}`)} volume={1} />
      )}

      {/* Licensed music bed (ducked under speech with 6-frame ramps) */}
      {audio.music && hasAsset(`audio/${audio.music}`) && (
        <Audio
          src={staticFile(`stamp-story/audio/${audio.music}`)}
          volume={musicVolumeAt}
          loop
        />
      )}

      {/* Per-beat SFX hits */}
      {beats.flatMap((beat) =>
        beat.sfx.map((hit, idx) => {
          const relPath = `sfx/${hit.name}.wav`;
          if (!hasAsset(relPath)) return null;
          const startFrame = Math.max(0, Math.round(hit.at * fps));
          const vol = hit.volume ?? DEFAULT_SFX_VOLUME[hit.name] ?? 0.35;
          return (
            <Sequence
              key={`${beat.id}-${hit.name}-${idx}`}
              from={startFrame}
              name={`SFX ${beat.id} ${hit.name}`}
            >
              <Audio src={staticFile(`stamp-story/${relPath}`)} volume={vol} />
            </Sequence>
          );
        }),
      )}
    </>
  );
};

