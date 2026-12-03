// ============================================================
// MOTION SCENES (school vlog, 2026-12-03): full-screen animated graphics that DEPICT what he says.
// What : nine 1080 x 1920, 30 fps scenes, each its own Remotion composition. Each is rendered to an mp4 and
//        dropped into the vlog as a full-screen `clip` shot (pipeline/vlog_render.py), on the exact words.
//        Every scene draws its own motion: nothing is a still picture with a caption.
// Use  : cd pipeline/remotion && npx remotion render src/motion/MotionRoot.tsx <Id> <out.mp4> --muted --crf=18
//        Text and numbers are props, so a scene is reused with other words (--props='{"line":"..."}').
// Never: never show a claim he did not make; no real person's photo or logo; text stays inside 90 percent of the width.
// ============================================================
import React from 'react';
import {AbsoluteFill, Composition, Easing, continueRender, delayRender, interpolate, registerRoot, spring, staticFile, useCurrentFrame} from 'remotion';
import {C, fontFamily} from '../theme';

const FPS = 30;
if (typeof document !== 'undefined') {            // Permanent Marker (Apache 2.0, google/fonts) for the hand-written big words
  const h = delayRender('Loading Permanent Marker');
  new FontFace('Permanent Marker', `url(${staticFile('PermanentMarker-Regular.ttf')})`).load().then((f) => { document.fonts.add(f); continueRender(h); });
}
const MARKER = '"Permanent Marker", "Plus Jakarta Sans", sans-serif';
const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const pop = (f: number, at: number, damping = 12) => spring({frame: f - at, fps: FPS, config: {damping, stiffness: 140}});
const Grain: React.FC = () => (
  <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 35%, rgba(255,255,255,0.06), rgba(0,0,0,0.45))'}} />
);
const Sky: React.FC<{t: number}> = ({t}) => (
  <AbsoluteFill style={{background: `linear-gradient(180deg, ${C.navyDeep} 0%, ${C.navy} ${40 - t * 20}%, #2a5bd7 100%)`}} />
);

// 1. Title card: "BACK TO MY SCHOOL", letters rise in, a yellow underline draws, a small line below
const Title: React.FC<{l1: string; l2: string; small: string}> = ({l1, l2, small}) => {
  const f = useCurrentFrame();
  const line = interpolate(f, [18, 42], [0, 100], {...clamp, easing: Easing.out(Easing.cubic)});
  return (
    <AbsoluteFill style={{background: `linear-gradient(160deg, ${C.navyDeep}, ${C.navy})`, alignItems: 'center', justifyContent: 'center'}}>
      <Grain />
      <div style={{textAlign: 'center', width: 940}}>
        {[l1, l2].map((t, i) => (
          <div key={i} style={{overflow: 'hidden', height: 170}}>
            <div style={{fontFamily, fontWeight: 800, fontSize: 124, lineHeight: '170px', whiteSpace: 'nowrap', color: i ? C.yellow : C.white,
              transform: `translateY(${(1 - pop(f, 4 + i * 6)) * 180}px)`}}>{t}</div>
          </div>
        ))}
        <div style={{height: 10, width: `${line}%`, background: C.yellow, margin: '26px auto 30px', borderRadius: 6}} />
        <div style={{fontFamily, fontWeight: 700, fontSize: 48, color: C.textDim, opacity: interpolate(f, [34, 52], [0, 1], clamp), letterSpacing: 4}}>{small}</div>
      </div>
    </AbsoluteFill>
  );
};

// 2. Quote card: a big quote mark, the word stamps in, then a red strike-through, then the answer drops under it
const Quote: React.FC<{word: string; answer: string}> = ({word, answer}) => {
  const f = useCurrentFrame();
  const stamp = pop(f, 6, 9); const strike = interpolate(f, [52, 66], [0, 100], {...clamp, easing: Easing.out(Easing.quad)});
  return (
    <AbsoluteFill style={{background: `linear-gradient(180deg, #0b0b12, ${C.navyDeep})`, alignItems: 'center', justifyContent: 'center'}}>
      <Grain />
      <div style={{position: 'absolute', top: 360, fontFamily: MARKER, fontSize: 420, color: C.yellow, opacity: 0.25, transform: `scale(${0.6 + 0.4 * pop(f, 0)})`}}>&ldquo;</div>
      <div style={{position: 'relative', transform: `scale(${0.4 + 0.6 * stamp}) rotate(${-4 * stamp}deg)`, opacity: stamp}}>
        <div style={{fontFamily: MARKER, fontSize: 210, color: C.white, textAlign: 'center', whiteSpace: 'nowrap'}}>{word}</div>
        <div style={{position: 'absolute', left: 0, top: '52%', height: 18, width: `${strike}%`, background: '#ff3b4a', borderRadius: 9, transform: 'rotate(-2deg)'}} />
      </div>
      <div style={{position: 'absolute', top: 1150, width: 920, textAlign: 'center', fontFamily, fontWeight: 800, fontSize: 84, lineHeight: 1.08, color: C.yellow,
        transform: `translateY(${(1 - pop(f, 70)) * 120}px)`, opacity: interpolate(f, [70, 82], [0, 1], clamp)}}>{answer}</div>
    </AbsoluteFill>
  );
};

// 3. Imagination is free: a price tag with a counter falling to zero, then a skyline of ideas grows
const Free: React.FC<{line: string}> = ({line}) => {
  const f = useCurrentFrame();
  const price = Math.round(interpolate(f, [8, 50], [5000, 0], {...clamp, easing: Easing.out(Easing.cubic)}));
  const bars = [0.35, 0.6, 0.45, 0.85, 0.55, 0.95, 0.7, 0.5];
  return (
    <AbsoluteFill style={{background: `linear-gradient(180deg, ${C.navyDeep}, ${C.navy} 70%, #1f4fc2)`, alignItems: 'center'}}>
      <Grain />
      <div style={{marginTop: 300, fontFamily, fontWeight: 700, fontSize: 56, color: C.textDim, letterSpacing: 6}}>THE PRICE OF IMAGINATION</div>
      <div style={{marginTop: 30, fontFamily, fontWeight: 800, fontSize: 280, color: price === 0 ? C.yellow : C.white, transform: `scale(${price === 0 ? 1 + 0.08 * Math.sin((f - 50) / 3) * Math.exp(-(f - 50) / 14) : 1})`}}>₦{price.toLocaleString('en-NG')}</div>
      <div style={{position: 'absolute', bottom: 0, left: 60, right: 60, height: 760, display: 'flex', alignItems: 'flex-end', gap: 18}}>
        {bars.map((b, i) => {
          const g = interpolate(f, [40 + i * 4, 70 + i * 4], [0, b], {...clamp, easing: Easing.out(Easing.back(1.4))});
          return <div key={i} style={{flex: 1, height: `${g * 100}%`, background: `linear-gradient(180deg, ${C.yellow}, ${C.blue})`, borderRadius: '14px 14px 0 0'}} />;
        })}
      </div>
      <div style={{position: 'absolute', top: 1000, width: 900, textAlign: 'center', fontFamily, fontWeight: 800, fontSize: 80, color: C.white, opacity: interpolate(f, [60, 76], [0, 1], clamp)}}>{line}</div>
    </AbsoluteFill>
  );
};

// 4. Negotiating with yourself: a target grade slides down a staircase, each step smaller
const Steps: React.FC<{labels: string[]; line: string}> = ({labels, line}) => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{background: `linear-gradient(180deg, ${C.navyDeep}, #101a45)`, alignItems: 'center'}}>
      <Grain />
      <div style={{marginTop: 300, fontFamily, fontWeight: 800, fontSize: 64, color: C.textDim, letterSpacing: 4}}>WHAT YOU AIM FOR</div>
      <div style={{position: 'relative', width: 900, height: 900, marginTop: 40}}>
        {labels.map((t, i) => {
          const a = pop(f, 10 + i * 22, 13); const shrink = 1 - i * 0.18;
          return (
            <div key={i} style={{position: 'absolute', left: i * 150, top: i * 250, width: 560, height: 200, borderRadius: 28, opacity: a,
              transform: `translateY(${(1 - a) * -120}px) scale(${shrink})`, transformOrigin: 'left top',
              background: i === 0 ? C.yellow : i === 1 ? '#c7b24a' : '#7d7a55', display: 'flex', alignItems: 'center', justifyContent: 'center',
              fontFamily, fontWeight: 800, fontSize: 120, color: C.navyDeep, boxShadow: '0 24px 50px rgba(0,0,0,0.5)'}}>{t}</div>
          );
        })}
      </div>
      <div style={{position: 'absolute', top: 1500, width: 900, textAlign: 'center', fontFamily, fontWeight: 800, fontSize: 78, color: C.white, opacity: interpolate(f, [70, 84], [0, 1], clamp)}}>{line}</div>
    </AbsoluteFill>
  );
};

// 5. Small mind: two salary bars. The big one grows, the small one is comfortable
const Compare: React.FC<{big: string; small: string; line: string}> = ({big, small, line}) => {
  const f = useCurrentFrame();
  const gb = interpolate(f, [10, 52], [0, 1], {...clamp, easing: Easing.out(Easing.cubic)});
  const gs = interpolate(f, [30, 48], [0, 1], {...clamp, easing: Easing.out(Easing.cubic)});
  return (
    <AbsoluteFill style={{background: `linear-gradient(180deg, ${C.navyDeep}, ${C.navy})`}}>
      <Grain />
      <div style={{position: 'absolute', top: 230, width: '100%', textAlign: 'center', fontFamily, fontWeight: 800, fontSize: 64, color: C.textDim, letterSpacing: 4}}>MONTHLY SALARY</div>
      <div style={{position: 'absolute', bottom: 420, left: 120, width: 340, height: 900 * gb, background: `linear-gradient(180deg, ${C.yellow}, #e0a800)`, borderRadius: '24px 24px 0 0'}} />
      <div style={{position: 'absolute', bottom: 420, right: 120, width: 340, height: 90 * gs, background: `linear-gradient(180deg, ${C.blueSoft}, ${C.blue})`, borderRadius: '24px 24px 0 0'}} />
      <div style={{position: 'absolute', bottom: 300, left: 60, width: 440, textAlign: 'center', whiteSpace: 'nowrap', fontFamily, fontWeight: 800, fontSize: 74, color: C.yellow, opacity: gb}}>{big}</div>
      <div style={{position: 'absolute', bottom: 300, right: 60, width: 440, textAlign: 'center', whiteSpace: 'nowrap', fontFamily, fontWeight: 800, fontSize: 74, color: C.blueSoft, opacity: gs}}>{small}</div>
      <div style={{position: 'absolute', bottom: 130, width: '100%', textAlign: 'center', fontFamily, fontWeight: 800, fontSize: 72, color: C.white, opacity: interpolate(f, [64, 78], [0, 1], clamp)}}>{line}</div>
    </AbsoluteFill>
  );
};

// 6. List with one shaking item at a time ("habits that break you"): chips drop in, then a red cross flashes on each
const Chips: React.FC<{title: string; items: string[]; line: string}> = ({title, items, line}) => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{background: 'linear-gradient(180deg, #14060a, #0a0d24)', alignItems: 'center'}}>
      <Grain />
      <div style={{marginTop: 260, fontFamily, fontWeight: 800, fontSize: 78, color: C.white, textAlign: 'center', width: 900, lineHeight: 1.05}}>{title}</div>
      <div style={{marginTop: 150, display: 'flex', flexDirection: 'column', gap: 44, alignItems: 'center'}}>
        {items.map((t, i) => {
          const a = pop(f, 14 + i * 12, 11); const x = interpolate(f, [60 + i * 8, 64 + i * 8], [0, 100], clamp);
          return (
            <div key={i} style={{position: 'relative', opacity: a, transform: `translateY(${(1 - a) * -150}px)`, background: '#1b2350', border: '3px solid #ff3b4a', borderRadius: 24,
              padding: '22px 64px', fontFamily, fontWeight: 800, fontSize: 96, color: C.white}}>
              {t}
              <div style={{position: 'absolute', left: 0, top: '50%', height: 12, width: `${x}%`, background: '#ff3b4a', borderRadius: 6}} />
            </div>
          );
        })}
      </div>
      <div style={{position: 'absolute', top: 1460, width: 900, textAlign: 'center', fontFamily, fontWeight: 800, fontSize: 80, color: C.yellow, opacity: interpolate(f, [84, 98], [0, 1], clamp)}}>{line}</div>
    </AbsoluteFill>
  );
};

// 7. Names that prove it: each name slides in as a tag, the last tag is a blank "YOU" that lights up
const Names: React.FC<{title: string; names: string[]; last: string}> = ({title, names, last}) => {
  const f = useCurrentFrame();
  const glow = 0.5 + 0.5 * Math.sin(f / 5);
  return (
    <AbsoluteFill style={{background: `linear-gradient(200deg, #2b0f3a, ${C.navyDeep})`, alignItems: 'center'}}>
      <Grain />
      <div style={{marginTop: 270, fontFamily, fontWeight: 800, fontSize: 70, color: C.textDim, letterSpacing: 3, textAlign: 'center', width: 900}}>{title}</div>
      <div style={{marginTop: 150, display: 'flex', flexDirection: 'column', gap: 44, alignItems: 'stretch', width: 900}}>
        {names.map((t, i) => {
          const a = pop(f, 12 + i * 16, 13);
          return <div key={i} style={{transform: `translateX(${(1 - a) * (i % 2 ? 900 : -900)}px)`, background: C.white, color: C.navyDeep, borderRadius: 26, padding: '26px 44px',
            fontFamily, fontWeight: 800, fontSize: 70, boxShadow: '0 20px 40px rgba(0,0,0,0.4)'}}>{t}</div>;
        })}
        {(() => { const a = pop(f, 12 + names.length * 16, 10); return (
          <div style={{transform: `scale(${0.6 + 0.4 * a})`, opacity: a, background: C.yellow, color: C.navyDeep, borderRadius: 26, padding: '30px 44px', textAlign: 'center',
            fontFamily: MARKER, fontSize: 120, boxShadow: `0 0 ${40 + 40 * glow}px ${C.yellow}`}}>{last}</div>); })()}
      </div>
    </AbsoluteFill>
  );
};

// 8. Two requests: the screen splits, two cards fill in with different things
const Split: React.FC<{head: string; left: string; right: string}> = ({head, left, right}) => {
  const f = useCurrentFrame();
  const s = interpolate(f, [4, 30], [0, 1], {...clamp, easing: Easing.out(Easing.cubic)});
  return (
    <AbsoluteFill style={{background: C.navyDeep}}>
      <div style={{position: 'absolute', left: 0, top: 0, width: 540 * s, height: 1920, background: `linear-gradient(180deg, #123a2a, #0d5a3c)`}} />
      <div style={{position: 'absolute', right: 0, top: 0, width: 540 * s, height: 1920, background: `linear-gradient(180deg, #1a2a6a, ${C.blue})`}} />
      <div style={{position: 'absolute', top: 250, width: '100%', textAlign: 'center', fontFamily, fontWeight: 800, fontSize: 88, color: C.white, opacity: interpolate(f, [8, 24], [0, 1], clamp)}}>{head}</div>
      <div style={{position: 'absolute', top: 760, left: 30, width: 480, textAlign: 'center', fontFamily, fontWeight: 800, fontSize: 96, color: C.white, opacity: interpolate(f, [34, 48], [0, 1], clamp), transform: `translateY(${(1 - pop(f, 34)) * 100}px)`}}>{left}</div>
      <div style={{position: 'absolute', top: 760, right: 30, width: 480, textAlign: 'center', fontFamily, fontWeight: 800, fontSize: 96, color: C.yellow, opacity: interpolate(f, [58, 72], [0, 1], clamp), transform: `translateY(${(1 - pop(f, 58)) * 100}px)`}}>{right}</div>
    </AbsoluteFill>
  );
};

// 9. Ending: three lines stack up, then the sky opens and a line rises like a sunrise
const Ending: React.FC<{lines: string[]; last: string}> = ({lines, last}) => {
  const f = useCurrentFrame();
  const t = interpolate(f, [60, 120], [0, 1], {...clamp, easing: Easing.inOut(Easing.cubic)});
  return (
    <AbsoluteFill>
      <Sky t={t} />
      <div style={{position: 'absolute', left: 0, right: 0, bottom: -300 + 700 * t, height: 600, borderRadius: '50%', background: `radial-gradient(circle, ${C.yellow}, rgba(255,210,63,0) 65%)`, opacity: 0.9 * t}} />
      <div style={{position: 'absolute', top: 360, width: '100%', textAlign: 'center'}}>
        {lines.map((l, i) => (
          <div key={i} style={{fontFamily, fontWeight: 800, fontSize: 106, lineHeight: 1.12, color: i === 0 ? C.yellow : C.white, opacity: interpolate(f, [8 + i * 14, 20 + i * 14], [0, 1], clamp),
            transform: `translateY(${(1 - pop(f, 8 + i * 14)) * 90}px)`}}>{l}</div>
        ))}
      </div>
      <div style={{position: 'absolute', bottom: 330, width: 900, left: 90, textAlign: 'center', fontFamily: MARKER, fontSize: 118, lineHeight: 1.1, color: C.white, opacity: interpolate(f, [86, 106], [0, 1], clamp),
        transform: `translateY(${(1 - t) * 80}px)`}}>{last}</div>
    </AbsoluteFill>
  );
};

const DUR = 120;
const Root: React.FC = () => (
  <>
    <Composition id="Title" component={Title} durationInFrames={DUR} fps={FPS} width={1080} height={1920} defaultProps={{l1: 'BACK TO MY', l2: 'OLD SCHOOL', small: 'SS3 · WAEC CLASS'}} />
    <Composition id="Quote" component={Quote} durationInFrames={DUR} fps={FPS} width={1080} height={1920} defaultProps={{word: 'DELULU', answer: 'Imagination is free.'}} />
    <Composition id="Free" component={Free} durationInFrames={DUR} fps={FPS} width={1080} height={1920} defaultProps={{line: 'So imagine the best.'}} />
    <Composition id="Steps" component={Steps} durationInFrames={DUR} fps={FPS} width={1080} height={1920} defaultProps={{labels: ['A1', 'B2', 'B3'], line: 'Do not negotiate with yourself.'}} />
    <Composition id="Compare" component={Compare} durationInFrames={DUR} fps={FPS} width={1080} height={1920} defaultProps={{big: '₦2M to ₦3M', small: '₦200K', line: 'A small mind settles.'}} />
    <Composition id="Chips" component={Chips} durationInFrames={DUR + 30} fps={FPS} width={1080} height={1920} defaultProps={{title: 'It starts as curiosity', items: ['GAMBLING', 'BETTING', 'SUBSTANCES', 'PORN'], line: 'Do not trade your future for pleasure.'}} />
    <Composition id="Names" component={Names} durationInFrames={DUR + 30} fps={FPS} width={1080} height={1920} defaultProps={{title: 'WOMEN DOING EXTRAORDINARY THINGS', names: ['Ngozi Okonjo-Iweala', 'Chimamanda Adichie'], last: 'YOU'}} />
    <Composition id="Split" component={Split} durationInFrames={DUR} fps={FPS} width={1080} height={1920} defaultProps={{head: 'TWO BOYS, TWO REQUESTS', left: 'HELP TO GET HOME', right: 'MY NUMBER'}} />
    <Composition id="Ending" component={Ending} durationInFrames={150} fps={FPS} width={1080} height={1920} defaultProps={{lines: ['Imagine greatness.', 'Work towards it.', 'Keep learning.'], last: 'The sky is just the starting point.'}} />
  </>
);
registerRoot(Root);
