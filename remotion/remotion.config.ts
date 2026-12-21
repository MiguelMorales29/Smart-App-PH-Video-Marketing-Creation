import {Config} from '@remotion/cli/config';

// Keep outputs clean and predictable. For 720p previews on the 2017 Intel MacBook Air,
// use `npm run render:720p` (--scale=0.6666667). Full 1080x1920 renders run in the cloud or Modal.
Config.setVideoImageFormat('jpeg');
Config.setOverwriteOutput(true);
Config.setChromiumOpenGlRenderer('angle');

