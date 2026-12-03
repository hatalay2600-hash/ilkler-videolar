import React from 'react';
import {Composition, Still} from 'remotion';
import {Video} from './Video';
import {Kapak} from './Kapak';
import {kare, SURE_SN} from './zaman';
import {H, W} from './ekran';

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="Video" component={Video} width={W} height={H} fps={30} durationInFrames={kare(SURE_SN)} />
    <Still id="Kapak" component={Kapak} width={W} height={H} />
  </>
);
