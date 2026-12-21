import React from 'react';
import {Composition} from 'remotion';
import {SmartAppReel, smartAppReelSchema, defaultSmartAppReelProps} from './SmartAppReel';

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
    </>
  );
};

