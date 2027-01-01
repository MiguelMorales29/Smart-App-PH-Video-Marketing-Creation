import React from 'react';
import { AbsoluteFill, useCurrentFrame } from 'remotion';
import { SCENES } from './AllScenes';

// 10 scenes x 300 frames = 3000 frames (100 s @ 30 fps; placeholder until voice is recorded)
export const SCENE_FRAMES = 300;
export const duration = SCENES.length * SCENE_FRAMES;
export const PREVIEW_FRAMES = SCENES.map((_, i) => i * SCENE_FRAMES + 180);

export const Film: React.FC = () => {
  const frame = useCurrentFrame();
  const idx = Math.min(SCENES.length - 1, Math.max(0, Math.floor(frame / SCENE_FRAMES)));
  const ActiveScene = SCENES[idx];
  return (
    <AbsoluteFill style={{ backgroundColor: '#0B1324' }}>
      <ActiveScene />
    </AbsoluteFill>
  );
};
