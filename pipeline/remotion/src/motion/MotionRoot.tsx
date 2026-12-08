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
            <div style={{fontFamily, fontWeight: 800, fontSize: 136, lineHeight: '170px', whiteSpace: 'nowrap', color: i ? C.yellow : C.white,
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
      <div style={{position: 'absolute', top: 760, left: 30, width: 480, textAlign: 'center', fontFamily, fontWeight: 800, fontSize: 76, color: C.white, opacity: interpolate(f, [34, 48], [0, 1], clamp), transform: `translateY(${(1 - pop(f, 34)) * 100}px)`}}>{left}</div>
      <div style={{position: 'absolute', top: 760, right: 30, width: 480, textAlign: 'center', fontFamily, fontWeight: 800, fontSize: 76, color: C.yellow, opacity: interpolate(f, [58, 72], [0, 1], clamp), transform: `translateY(${(1 - pop(f, 58)) * 100}px)`}}>{right}</div>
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


// 10. Before and after (Thanksgiving, 2026-12-08): the old number pops in, a red line strikes it, an arrow,
//     the new number slams in yellow and glows. dir 'down' = cheaper or faster, 'up' = a better score.
const Change: React.FC<{head: string; from: string; to: string; sub: string; dir: string}> = ({head, from, to, sub, dir}) => {
  const f = useCurrentFrame();
  const a = pop(f, 4, 12); const strike = interpolate(f, [30, 42], [0, 100], {...clamp, easing: Easing.out(Easing.quad)});
  const arrow = interpolate(f, [40, 54], [0, 1], {...clamp, easing: Easing.out(Easing.cubic)}); const b = pop(f, 52, 9);
  const glow = f > 52 ? 30 + 20 * Math.sin((f - 52) / 4) : 0;
  return (
    <AbsoluteFill style={{background: `linear-gradient(180deg, ${C.navyDeep}, ${C.navy} 75%, #16348f)`, alignItems: 'center'}}>
      <Grain />
      <div style={{marginTop: 250, fontFamily, fontWeight: 800, fontSize: 62, color: C.textDim, letterSpacing: 5, textAlign: 'center', width: 940}}>{head}</div>
      <div style={{position: 'relative', marginTop: 120, opacity: a, transform: `scale(${0.6 + 0.4 * a})`}}>
        <div style={{fontFamily, fontWeight: 800, fontSize: 190, color: C.white, opacity: 1 - 0.45 * (strike / 100), whiteSpace: 'nowrap'}}>{from}</div>
        <div style={{position: 'absolute', left: -20, right: -20, top: '50%', height: 16, width: `calc(${strike}% + 40px)`, background: '#ff3b4a', borderRadius: 8, transform: 'rotate(-4deg)'}} />
      </div>
      <div style={{marginTop: 20, fontFamily, fontWeight: 800, fontSize: 150, color: C.blueSoft, opacity: arrow, transform: `translateY(${(1 - arrow) * -60}px)`}}>{dir === 'up' ? '\u2191' : '\u2193'}</div>
      <div style={{marginTop: 10, fontFamily, fontWeight: 800, fontSize: 250, color: C.yellow, whiteSpace: 'nowrap', opacity: Math.min(1, b * 1.4),
        transform: `scale(${1.6 - 0.6 * b})`, textShadow: `0 0 ${glow}px rgba(255,210,63,0.7)`}}>{to}</div>
      <div style={{position: 'absolute', top: 1500, width: 920, textAlign: 'center', fontFamily, fontWeight: 800, fontSize: 70, lineHeight: 1.1, color: C.white,
        opacity: interpolate(f, [70, 84], [0, 1], clamp), transform: `translateY(${(1 - pop(f, 70)) * 60}px)`}}>{sub}</div>
    </AbsoluteFill>
  );
};

// 11. A count in one year: the number rolls up from 0, then a tag for each thing pops in under it
const Count: React.FC<{head: string; n: number; label: string; tags: string[]}> = ({head, n, label, tags}) => {
  const f = useCurrentFrame();
  const v = Math.round(interpolate(f, [10, 40], [0, n], {...clamp, easing: Easing.out(Easing.cubic)}));
  const land = f >= 40 ? 1 + 0.1 * Math.sin((f - 40) / 2.5) * Math.exp(-(f - 40) / 10) : 1;
  return (
    <AbsoluteFill style={{background: `linear-gradient(160deg, ${C.navyDeep}, ${C.navy} 60%, #1f4fc2)`, alignItems: 'center'}}>
      <Grain />
      <div style={{marginTop: 260, fontFamily, fontWeight: 800, fontSize: 70, color: C.textDim, letterSpacing: 6}}>{head}</div>
      <div style={{marginTop: 10, fontFamily, fontWeight: 800, fontSize: 420, lineHeight: 1, color: C.yellow, transform: `scale(${land})`}}>{v}</div>
      <div style={{marginTop: 10, fontFamily, fontWeight: 800, fontSize: 84, color: C.white}}>{label}</div>
      <div style={{marginTop: 90, display: 'flex', flexDirection: 'column', gap: 30, alignItems: 'center'}}>
        {tags.map((t, i) => { const a = pop(f, 48 + i * 10, 12); return (
          <div key={i} style={{opacity: a, transform: `translateX(${(1 - a) * (i % 2 ? 700 : -700)}px)`, background: C.white, color: C.navyDeep, borderRadius: 22,
            padding: '20px 48px', fontFamily, fontWeight: 800, fontSize: 60, boxShadow: '0 16px 36px rgba(0,0,0,0.4)'}}>{t}</div>); })}
      </div>
    </AbsoluteFill>
  );
};

// 12. Prayers answered: each thing prayed for drops in, a green tick draws on it, then the line fades in
const Ticks: React.FC<{title: string; items: string[]; line: string}> = ({title, items, line}) => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{background: `linear-gradient(180deg, #0a1030, ${C.navy})`, alignItems: 'center'}}>
      <Grain />
      <div style={{marginTop: 280, fontFamily, fontWeight: 800, fontSize: 84, color: C.white}}>{title}</div>
      <div style={{marginTop: 130, display: 'flex', flexDirection: 'column', gap: 50, alignItems: 'stretch', width: 860}}>
        {items.map((t, i) => {
          const a = pop(f, 10 + i * 12, 12); const k = interpolate(f, [40 + i * 10, 50 + i * 10], [0, 1], clamp);
          return (
            <div key={i} style={{display: 'flex', alignItems: 'center', gap: 36, opacity: a, transform: `translateY(${(1 - a) * -120}px)`, background: '#16224f',
              border: `3px solid ${k > 0.5 ? '#2ecc71' : C.blueSoft}`, borderRadius: 26, padding: '26px 40px'}}>
              <svg width="96" height="96" viewBox="0 0 96 96"><rect x="4" y="4" width="88" height="88" rx="18" fill="none" stroke={C.blueSoft} strokeWidth="6" />
                <path d="M22 50 L42 68 L76 28" fill="none" stroke="#2ecc71" strokeWidth="12" strokeLinecap="round" strokeLinejoin="round" strokeDasharray="90" strokeDashoffset={90 * (1 - k)} /></svg>
              <div style={{fontFamily, fontWeight: 800, fontSize: 78, color: C.white, whiteSpace: 'nowrap'}}>{t}</div>
            </div>
          );
        })}
      </div>
      <div style={{position: 'absolute', top: 1420, width: 900, textAlign: 'center', fontFamily: MARKER, fontSize: 100, color: C.yellow, opacity: interpolate(f, [72, 88], [0, 1], clamp)}}>{line}</div>
    </AbsoluteFill>
  );
};

// ===== CALM OBJECT SCENES (Thanksgiving v2, his note 2026-12-08: "you could not even use HTML to create maybe a phone, SVG
// phone... create some objects on your own. This type of video is supposed to be calmer.") Every scene draws real objects in
// SVG, moves slowly (ease in and out, no bounce), and holds still at the end. =====
const ease = (f: number, a: number, b: number) => interpolate(f, [a, b], [0, 1], {...clamp, easing: Easing.inOut(Easing.cubic)});
const Calm: React.FC<{children: React.ReactNode}> = ({children}) => (
  <AbsoluteFill style={{background: `radial-gradient(ellipse at 50% 40%, #13265f 0%, ${C.navy} 45%, ${C.navyDeep} 100%)`, alignItems: 'center'}}>{children}</AbsoluteFill>
);
const Title2: React.FC<{t: string; f: number; at?: number; top?: number}> = ({t, f, at = 0, top = 230}) => (
  <div style={{position: 'absolute', top, width: 960, textAlign: 'center', fontFamily, fontWeight: 700, fontSize: 64, letterSpacing: 3, color: C.textDim,
    opacity: ease(f, at, at + 20), transform: `translateY(${(1 - ease(f, at, at + 20)) * 20}px)`}}>{t}</div>
);
const Line2: React.FC<{t: string; f: number; at: number; top?: number; color?: string}> = ({t, f, at, top = 1480, color = C.yellow}) => (
  <div style={{position: 'absolute', top, width: 940, textAlign: 'center', fontFamily, fontWeight: 800, fontSize: 76, lineHeight: 1.1, color,
    opacity: ease(f, at, at + 24), transform: `translateY(${(1 - ease(f, at, at + 24)) * 24}px)`}}>{t}</div>
);
const Tick: React.FC<{k: number; x: number; y: number}> = ({k, x, y}) => (
  <g transform={`translate(${x},${y})`} opacity={Math.min(1, k * 2)}>
    <circle r="46" fill="#1f9d5b" /><path d="M-20 2 L-5 17 L22 -14" fill="none" stroke="#fff" strokeWidth="10" strokeLinecap="round" strokeLinejoin="round" strokeDasharray="70" strokeDashoffset={70 * (1 - k)} />
  </g>
);
const PhoneSvg: React.FC<{glow: number}> = ({glow}) => (
  <g>
    <rect x="-110" y="-215" width="220" height="430" rx="34" fill="#0b1124" stroke="#9fb3ff" strokeWidth="6" />
    <rect x="-96" y="-195" width="192" height="380" rx="20" fill={`rgba(43,107,255,${0.25 + 0.5 * glow})`} />
    <rect x="-34" y="-207" width="68" height="10" rx="5" fill="#9fb3ff" />
    <circle cx="0" cy="-60" r="38" fill="none" stroke="#fff" strokeWidth="7" opacity={0.85} />
    <path d="M-60 40 h120 M-60 75 h90 M-60 110 h105" stroke="#fff" strokeWidth="9" strokeLinecap="round" opacity={0.6} />
  </g>
);
const HouseSvg: React.FC<{glow: number}> = ({glow}) => (
  <g>
    <path d="M-170 -10 L0 -160 L170 -10" fill="none" stroke={C.yellow} strokeWidth="14" strokeLinejoin="round" strokeLinecap="round" />
    <rect x="-130" y="-30" width="260" height="210" rx="10" fill="#0b1124" stroke="#9fb3ff" strokeWidth="6" />
    <rect x="-36" y="70" width="72" height="110" rx="6" fill={`rgba(255,210,63,${0.3 + 0.6 * glow})`} />
    <rect x="-105" y="10" width="56" height="50" rx="5" fill={`rgba(255,210,63,${0.2 + 0.7 * glow})`} />
    <rect x="49" y="10" width="56" height="50" rx="5" fill={`rgba(255,210,63,${0.2 + 0.7 * glow})`} />
  </g>
);

// 13. Prayers answered: a phone, then a house, come in slowly; each gets a green tick; then the line.
const Prayed2: React.FC<{title: string; a: string; b: string; line: string}> = ({title, a, b, line}) => {
  const f = useCurrentFrame();
  const p1 = ease(f, 8, 38), p2 = ease(f, 30, 60), t1 = ease(f, 48, 62), t2 = ease(f, 66, 80);
  return (
    <Calm>
      <Title2 t={title} f={f} />
      <svg width="1080" height="1100" style={{position: 'absolute', top: 360}} viewBox="0 0 1080 1100">
        <g transform={`translate(300,${470 + (1 - p1) * 60})`} opacity={p1}><PhoneSvg glow={t1} /><Tick k={t1} x={110} y={-200} /></g>
        <g transform={`translate(790,${520 + (1 - p2) * 60})`} opacity={p2}><HouseSvg glow={t2} /><Tick k={t2} x={150} y={-150} /></g>
        <text x="300" y="790" textAnchor="middle" fill="#fff" fontFamily={fontFamily} fontWeight={700} fontSize="50" opacity={p1}>{a}</text>
        <text x="790" y="790" textAnchor="middle" fill="#fff" fontFamily={fontFamily} fontWeight={700} fontSize="50" opacity={p2}>{b}</text>
      </svg>
      <Line2 t={line} f={f} at={96} />
    </Calm>
  );
};

// 14. Where the mind goes: a head in profile, a thought cloud above it; in the cloud the next thing glows, below it what we
// already have dims.
const Mind2: React.FC<{title: string; want: string; have: string}> = ({title, want, have}) => {
  const f = useCurrentFrame();
  const head = ease(f, 4, 30), cloud = ease(f, 22, 50), dim = ease(f, 60, 90);
  return (
    <Calm>
      <Title2 t={title} f={f} />
      <svg width="1080" height="1300" style={{position: 'absolute', top: 330}} viewBox="0 0 1080 1300">
        <g opacity={cloud} transform={`translate(540,${330 - (1 - cloud) * 30})`}>
          {[[-190, 20, 110], [-70, -50, 140], [80, -40, 130], [200, 30, 100], [0, 60, 150]].map(([x, y, r], i) => <circle key={i} cx={x} cy={y} r={r} fill="#1b3a8f" />)}
          <text x="0" y="0" textAnchor="middle" fill={C.yellow} fontFamily={fontFamily} fontWeight={800} fontSize="66"
            style={{filter: `drop-shadow(0 0 ${12 + 18 * dim}px rgba(255,210,63,0.8))`}}>
            {want.split(' / ').map((w, i) => <tspan key={i} x="0" dy={i ? 78 : 0}>{w}</tspan>)}</text>
        </g>
        {[0, 1, 2].map((i) => <circle key={i} cx={400 - i * 40} cy={560 + i * 55} r={26 - i * 6} fill="#1b3a8f" opacity={ease(f, 30 + i * 6, 44 + i * 6)} />)}
        <g opacity={head} transform="translate(150,760)">
          <path d="M60 0 C 160 -10 230 60 230 160 C 230 230 200 260 200 300 L 210 380 L 120 380 L 115 330 C 60 335 40 300 45 260 L 20 250 L 45 200 C 0 190 0 30 60 0 Z"
            fill="#0b1124" stroke="#9fb3ff" strokeWidth="6" />
        </g>
        <text x="700" y="1040" textAnchor="middle" fill="#fff" fontFamily={fontFamily} fontWeight={700} fontSize="54" opacity={0.95 - 0.7 * dim}>{have}</text>
        <path d="M470 1025 h460" stroke="#ff6b6b" strokeWidth="6" strokeLinecap="round" opacity={dim} strokeDasharray="460" strokeDashoffset={460 * (1 - dim)} />
      </svg>
    </Calm>
  );
};

// 15. Three softwares in one year: a laptop, a tablet and a phone come in one at a time, a calm counter climbs to 3.
const Three2: React.FC<{head: string; label: string; tags: string[]}> = ({head, label, tags}) => {
  const f = useCurrentFrame();
  const k = [ease(f, 10, 36), ease(f, 32, 58), ease(f, 54, 80)];
  const n = k.filter((x) => x > 0.5).length;
  const scr = (x: number, y: number, w: number, h: number, c: string) => <rect x={x} y={y} width={w} height={h} rx="10" fill={c} />;
  return (
    <Calm>
      <Title2 t={head} f={f} />
      <div style={{position: 'absolute', top: 320, fontFamily, fontWeight: 800, fontSize: 300, color: C.yellow, lineHeight: 1}}>{n}</div>
      <div style={{position: 'absolute', top: 640, fontFamily, fontWeight: 700, fontSize: 64, color: C.white}}>{label}</div>
      <svg width="1080" height="760" style={{position: 'absolute', top: 780}} viewBox="0 0 1080 760">
        <g opacity={k[0]} transform={`translate(200,${260 + (1 - k[0]) * 50})`}>
          <rect x="-150" y="-110" width="300" height="200" rx="14" fill="#0b1124" stroke="#9fb3ff" strokeWidth="6" />{scr(-132, -92, 264, 164, '#20307a')}
          <path d="M-185 95 h370 l-25 22 h-320 Z" fill="#9fb3ff" />
          <path d="M-100 -50 h150 M-100 -15 h200 M-100 20 h120" stroke="#fff" strokeWidth="10" strokeLinecap="round" opacity={0.6} />
        </g>
        <g opacity={k[1]} transform={`translate(540,${250 + (1 - k[1]) * 50})`}>
          <rect x="-110" y="-150" width="220" height="300" rx="22" fill="#0b1124" stroke="#9fb3ff" strokeWidth="6" />{scr(-94, -132, 188, 264, '#145c45')}
          <path d="M-12 -40 h24 v-24 h24 v24 h24 v24 h-24 v24 h-24 v-24 h-24 Z" fill="#fff" opacity={0.85} transform="translate(-12,10)" />
        </g>
        <g opacity={k[2]} transform={`translate(860,${270 + (1 - k[2]) * 50})`}>
          <rect x="-70" y="-135" width="140" height="270" rx="24" fill="#0b1124" stroke="#9fb3ff" strokeWidth="6" />{scr(-58, -118, 116, 236, '#5a2a7a')}
          <circle cx="0" cy="-20" r="30" fill="none" stroke="#fff" strokeWidth="7" opacity={0.85} />
        </g>
        {tags.map((t, i) => <text key={i} x={[200, 540, 860][i]} y="520" textAnchor="middle" fill="#fff" fontFamily={fontFamily} fontWeight={700} fontSize="40" opacity={k[i]}>{t}</text>)}
      </svg>
    </Calm>
  );
};

// 16. Cost: a tall stack of coins sinks to one small coin; the old price fades and is struck, the new one comes in.
const Coins2: React.FC<{head: string; from: string; to: string; sub: string}> = ({head, from, to, sub}) => {
  const f = useCurrentFrame();
  const shrink = ease(f, 30, 70), newer = ease(f, 60, 84), strike = ease(f, 40, 56);
  const N = 9, shown = Math.max(1, Math.round(N - (N - 1) * shrink));
  return (
    <Calm>
      <Title2 t={head} f={f} />
      <svg width="1080" height="900" style={{position: 'absolute', top: 330}} viewBox="0 0 1080 900">
        {Array.from({length: shown}).map((_, i) => (
          <g key={i} transform={`translate(540,${720 - i * 50})`} opacity={ease(f, 4 + i * 2, 16 + i * 2)}>
            <ellipse cx="0" cy="16" rx="150" ry="40" fill="#b88a00" /><rect x="-150" y="-10" width="300" height="26" fill="#b88a00" />
            <ellipse cx="0" cy="-10" rx="150" ry="40" fill={C.yellow} /><ellipse cx="0" cy="-10" rx="110" ry="26" fill="none" stroke="#b88a00" strokeWidth="5" />
          </g>
        ))}
      </svg>
      <div style={{position: 'absolute', top: 1240, display: 'flex', gap: 60, alignItems: 'center', fontFamily, fontWeight: 800}}>
        <div style={{position: 'relative', fontSize: 110, color: C.white, opacity: 1 - 0.5 * strike}}>{from}
          <div style={{position: 'absolute', left: -10, top: '52%', height: 10, width: `${strike * 105}%`, background: '#ff6b6b', borderRadius: 5}} /></div>
        <div style={{fontSize: 90, color: C.blueSoft, opacity: newer}}>&rarr;</div>
        <div style={{fontSize: 130, color: C.yellow, opacity: newer}}>{to}</div>
      </div>
      <Line2 t={sub} f={f} at={92} top={1460} color={C.white} />
    </Calm>
  );
};

// 17. Time: a stopwatch hand sweeps slowly, the old time is struck, the new time comes in, slides fan out beside it.
const Clock2: React.FC<{head: string; from: string; to: string; sub: string}> = ({head, from, to, sub}) => {
  const f = useCurrentFrame();
  const sweep = interpolate(f, [0, 110], [0, 300], clamp), strike = ease(f, 40, 56), newer = ease(f, 56, 80), fan = ease(f, 64, 96);
  return (
    <Calm>
      <Title2 t={head} f={f} />
      <svg width="1080" height="900" style={{position: 'absolute', top: 330}} viewBox="0 0 1080 900">
        <g transform="translate(400,430)" opacity={ease(f, 2, 20)}>
          <rect x="-30" y="-290" width="60" height="50" rx="10" fill="#9fb3ff" />
          <circle r="230" fill="#0b1124" stroke="#9fb3ff" strokeWidth="12" />
          {Array.from({length: 12}).map((_, i) => <line key={i} x1="0" y1="-200" x2="0" y2="-175" stroke="#9fb3ff" strokeWidth="8" transform={`rotate(${i * 30})`} />)}
          <line x1="0" y1="20" x2="0" y2="-185" stroke={C.yellow} strokeWidth="12" strokeLinecap="round" transform={`rotate(${sweep})`} />
          <circle r="16" fill={C.yellow} />
        </g>
        {[0, 1, 2, 3].map((i) => (
          <g key={i} transform={`translate(${790 + fan * i * 22},${300 + fan * i * 70}) rotate(${-8 + fan * i * 6})`} opacity={fan}>
            <rect x="-120" y="-75" width="240" height="150" rx="12" fill="#fff" />
            <rect x="-95" y="-50" width="120" height="16" rx="6" fill={C.blue} /><rect x="-95" y="-15" width="190" height="10" rx="5" fill="#c8d3f5" />
            <rect x="-95" y="8" width="160" height="10" rx="5" fill="#c8d3f5" />
          </g>
        ))}
      </svg>
      <div style={{position: 'absolute', top: 1240, display: 'flex', gap: 50, alignItems: 'center', fontFamily, fontWeight: 800}}>
        <div style={{position: 'relative', fontSize: 100, color: C.white, opacity: 1 - 0.5 * strike}}>{from}
          <div style={{position: 'absolute', left: -10, top: '52%', height: 10, width: `${strike * 105}%`, background: '#ff6b6b', borderRadius: 5}} /></div>
        <div style={{fontSize: 80, color: C.blueSoft, opacity: newer}}>&rarr;</div>
        <div style={{fontSize: 110, color: C.yellow, opacity: newer}}>{to}</div>
      </div>
      <Line2 t={sub} f={f} at={96} top={1460} color={C.white} />
    </Calm>
  );
};

// 18. Security: a shield with a ring that fills slowly from the old score to the new one, then a padlock closes.
const Shield2: React.FC<{head: string; a: number; b: number; sub: string}> = ({head, a, b, sub}) => {
  const f = useCurrentFrame();
  const v = interpolate(f, [10, 30, 50, 90], [0, a, a, b], {...clamp, easing: Easing.inOut(Easing.cubic)});
  const lock = ease(f, 88, 104); const R = 300, L = 2 * Math.PI * R;
  return (
    <Calm>
      <Title2 t={head} f={f} />
      <svg width="1080" height="1000" style={{position: 'absolute', top: 330}} viewBox="0 0 1080 1000">
        <g transform="translate(540,480)">
          <circle r={R} fill="none" stroke="#1b2a63" strokeWidth="34" />
          <circle r={R} fill="none" stroke={v > a + 0.05 ? '#2ecc71' : C.yellow} strokeWidth="34" strokeLinecap="round" strokeDasharray={L} strokeDashoffset={L * (1 - v / 10)} transform="rotate(-90)" />
          <path d="M0 -190 L150 -130 V10 C150 110 80 170 0 210 C-80 170 -150 110 -150 10 V-130 Z" fill="#0b1124" stroke="#9fb3ff" strokeWidth="8" />
          <rect x="-55" y="-10" width="110" height="90" rx="14" fill={C.yellow} opacity={0.4 + 0.6 * lock} />
          <path d={`M-35 -10 V${-55 + 25 * lock} A35 35 0 0 1 35 ${-55 + 25 * lock} V-10`} fill="none" stroke={C.yellow} strokeWidth="14" opacity={0.4 + 0.6 * lock} />
        </g>
        <text x="540" y="930" textAnchor="middle" fill={C.white} fontFamily={fontFamily} fontWeight={800} fontSize="130">{(Math.round(v * 2) / 2).toFixed(1).replace('.0', '')}/10</text>
      </svg>
      <Line2 t={sub} f={f} at={100} top={1500} color={C.white} />
    </Calm>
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
    <Composition id="Change" component={Change} durationInFrames={DUR} fps={FPS} width={1080} height={1920} defaultProps={{head: 'COST OF ONE SESSION', from: '$2-3', to: '< 1\u00a2', sub: 'I kept refining.', dir: 'down'}} />
    <Composition id="Count" component={Count} durationInFrames={DUR} fps={FPS} width={1080} height={1920} defaultProps={{head: 'ONE YEAR LATER', n: 3, label: 'SOFTWARES BUILT', tags: ['An AI platform', 'A hospital system', 'A partner build']}} />
    <Composition id="Ticks" component={Ticks} durationInFrames={DUR} fps={FPS} width={1080} height={1920} defaultProps={{title: 'WE PRAYED FOR', items: ['A new phone', 'A new apartment'], line: 'and we got it.'}} />
    <Composition id="Prayed2" component={Prayed2} durationInFrames={150} fps={FPS} width={1080} height={1920} defaultProps={{title: 'WE PRAYED FOR', a: 'A new phone', b: 'A new home', line: 'Then we forget.'}} />
    <Composition id="Mind2" component={Mind2} durationInFrames={150} fps={FPS} width={1080} height={1920} defaultProps={{title: 'OUR MIND IS ON', want: 'What we are / yet to have', have: 'What we already have'}} />
    <Composition id="Three2" component={Three2} durationInFrames={150} fps={FPS} width={1080} height={1920} defaultProps={{head: 'ONE YEAR LATER', label: 'softwares built', tags: ['AI platform', 'Hospital system', 'Partner build']}} />
    <Composition id="Coins2" component={Coins2} durationInFrames={150} fps={FPS} width={1080} height={1920} defaultProps={{head: 'COST OF ONE SESSION', from: '$2-3', to: '< 1\u00a2', sub: 'I kept refining.'}} />
    <Composition id="Clock2" component={Clock2} durationInFrames={150} fps={FPS} width={1080} height={1920} defaultProps={{head: 'TIME TO PRODUCE', from: '2-3 min', to: '< 1 min', sub: 'More than 10 slides.'}} />
    <Composition id="Shield2" component={Shield2} durationInFrames={150} fps={FPS} width={1080} height={1920} defaultProps={{head: 'SECURITY SCORE', a: 8, b: 9.5, sub: 'After the upgrade.'}} />
    <Composition id="Ending" component={Ending} durationInFrames={180} fps={FPS} width={1080} height={1920} defaultProps={{lines: ['Imagine greatness.', 'Work towards it.', 'Keep learning.'], last: 'The sky is just the starting point.'}} />
  </>
);
registerRoot(Root);
