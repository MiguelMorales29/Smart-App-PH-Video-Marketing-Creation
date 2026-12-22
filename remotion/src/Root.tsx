import React from 'react';
import {Composition} from 'remotion';
import {SmartAppReel, smartAppReelSchema, defaultSmartAppReelProps} from './SmartAppReel';
import {ShotCraftSpotlightTest} from './ShotCraftSpotlightTest';
import {CoinDrop3D} from './CoinDrop3D';
import {
  StampStory,
  calculateStampStoryMetadata,
  defaultStampStoryProps,
} from './videos/stamp-story/StampStory';
import {stampStoryPropsSchema} from './videos/stamp-story/data/schema';

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition
        id="SmartAppReel"
        component={SmartAppReel}
        durationInFrames={450}
        fps={30}
        width={1080}
        height={1920}
        schema={smartAppReelSchema}
        defaultProps={defaultSmartAppReelProps}
      />
      <Composition
        id="ShotCraftSpotlightTest"
        component={ShotCraftSpotlightTest}
        durationInFrames={150}
        fps={30}
        width={1080}
        height={1920}
      />
      <Composition
        id="CoinDrop3D"
        component={CoinDrop3D}
        durationInFrames={150}
        fps={30}
        width={1080}
        height={1920}
      />
      <Composition
        id="StampStory"
        component={StampStory}
        durationInFrames={2790}
        fps={30}
        width={1080}
        height={1920}
        schema={stampStoryPropsSchema}
        defaultProps={defaultStampStoryProps}
        calculateMetadata={calculateStampStoryMetadata}
      />
    </>
  );
};
