// Water Station Vox — Variant 2, Round 3 (23 shots, 2670 frames = 89.0 s @ 30 fps)
// Voice starts at frame 0 (never cut or moved). NO background music (Juan adds it later).
import React from 'react';
import { AbsoluteFill, Audio, Sequence, staticFile } from 'remotion';
import { Cues } from '../../kit/sound';
import { ForegroundSweep, PaperTearWipe, V3Fonts } from './components/StageV3';
import { VoiceCaption } from './components/KitV3';
import { FILM_FRAMES, SHOTS, V3_SFX_CUES } from './v3/timeline';

import { Shot01 } from './ScenesV3/Shot01';
import { Shot02 } from './ScenesV3/Shot02';
import { Shot03 } from './ScenesV3/Shot03';
import { Shot04 } from './ScenesV3/Shot04';
import { Shot05 } from './ScenesV3/Shot05';
import { Shot06 } from './ScenesV3/Shot06';
import { Shot07 } from './ScenesV3/Shot07';
import { Shot08 } from './ScenesV3/Shot08';
import { Shot09 } from './ScenesV3/Shot09';
import { Shot10 } from './ScenesV3/Shot10';
import { Shot11 } from './ScenesV3/Shot11';
import { Shot12 } from './ScenesV3/Shot12';
import { Shot13 } from './ScenesV3/Shot13';
import { Shot14 } from './ScenesV3/Shot14';
import { Shot15 } from './ScenesV3/Shot15';
import { Shot16 } from './ScenesV3/Shot16';
import { Shot17 } from './ScenesV3/Shot17';
import { Shot18 } from './ScenesV3/Shot18';
import { Shot19 } from './ScenesV3/Shot19';
import { Shot20 } from './ScenesV3/Shot20';
import { Shot21 } from './ScenesV3/Shot21';
import { Shot22 } from './ScenesV3/Shot22';
import { Shot23 } from './ScenesV3/Shot23';

export const DURATION_V3 = FILM_FRAMES;

const PlaceholderShot: React.FC<{ id: number }> = ({ id }) => (
  <AbsoluteFill style={{ background: '#102044', alignItems: 'center', justifyContent: 'center', color: '#FFD60A', fontSize: 64, fontWeight: 900 }}>
    Shot {id}
  </AbsoluteFill>
);

const SHOT_MAP: Record<number, React.FC> = {
  1: Shot01,
  2: Shot02,
  3: Shot03,
  4: Shot04,
  5: Shot05,
  6: Shot06,
  7: Shot07,
  8: Shot08,
  9: Shot09,
  10: Shot10,
  11: Shot11,
  12: Shot12,
  13: Shot13,
  14: Shot14,
  15: Shot15,
  16: Shot16,
  17: Shot17,
  18: Shot18,
  19: Shot19,
  20: Shot20,
  21: Shot21,
  22: Shot22,
  23: Shot23,
};

export const FilmV3: React.FC = () => {
  return (
    <AbsoluteFill style={{ backgroundColor: '#0B1324' }}>
      <V3Fonts />

      {/* Juan's recorded voiceover, untouched, starting at frame 0 */}
      <Audio src={staticFile('v3/voice/voice-variant2.mp3')} volume={1} />

      {/* Exact action-synced SFX cues (-8 to -12 dB under voice) */}
      <Cues cues={V3_SFX_CUES} />

      {/* 23 timed shots from voice2-timing.json */}
      {SHOTS.map((s) => {
        const Comp = SHOT_MAP[s.id];
        return (
          <Sequence key={s.id} from={s.from} durationInFrames={s.dur} name={`Shot ${String(s.id).padStart(2, '0')}`}>
            {Comp ? <Comp /> : <PlaceholderShot id={s.id} />}
          </Sequence>
        );
      })}

      {/* Vertical-aware transition wipes between key shot groups */}
      <PaperTearWipe start={SHOTS[1].from - 5} dur={11} color="#F7E8CC" />
      <ForegroundSweep start={SHOTS[4].from - 5} dur={11} color="#0D265C" dir="left" />
      <PaperTearWipe start={SHOTS[5].from - 5} dur={11} color="#FFF8E8" />
      <ForegroundSweep start={SHOTS[9].from - 5} dur={11} color="#C87816" dir="right" />
      <PaperTearWipe start={SHOTS[11].from - 5} dur={11} color="#0D1E42" />
      <ForegroundSweep start={SHOTS[12].from - 5} dur={11} color="#16409B" dir="left" />
      <PaperTearWipe start={SHOTS[14].from - 5} dur={11} color="#F7E8CC" />
      <ForegroundSweep start={SHOTS[17].from - 5} dur={11} color="#0E2B6E" dir="right" />
      <PaperTearWipe start={SHOTS[19].from - 5} dur={11} color="#FFF8E8" />
      <ForegroundSweep start={SHOTS[21].from - 5} dur={11} color="#B8381A" dir="left" />

      {/* Top-level word-synced caption (locked script, sits above y=1455, x 60..905) */}
      <VoiceCaption bottom={472} />
    </AbsoluteFill>
  );
};

