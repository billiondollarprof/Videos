// ============================================================
// TALK: a calm talking video, built over his OWN footage (Competence Over Gender, 2026-12-13).
// What : his graded video (public/talk_base.mp4) full screen, with
//        1. a slow camera: zoom in or out a little per shot, and now and then a mirror flip at a sentence start;
//        2. short lines in the HEADROOM above his head (never over his face);
//        3. "corner" scenes: his video glides into the top-left corner, a calm SVG animation fills the rest,
//           then he glides back to full screen. He is NEVER taken off the screen (his brief);
//        4. captions low on the screen: 1 to 3 words, the word being said in yellow.
// Use  : cp projects/<name>/work/base.mp4 public/talk_base.mp4
//        npx remotion render src/talk/TalkRoot.tsx Talk out.mp4 --props=projects/<name>/work/talk.json --muted
//        Everything (words, shots, lines, scenes) comes from the props file, so the next video only needs a new JSON.
// Never: never cover his mouth; never white text on the light ceiling (lines sit on a navy pill); never a claim he
//        did not make (every line on screen is his words); no sound here (his sound is muxed in afterwards, untouched).
// ============================================================
import React from 'react';
import {AbsoluteFill, Composition, Easing, Img, OffthreadVideo, interpolate, registerRoot, spring, staticFile, useCurrentFrame} from 'remotion';
import {C, fontFamily} from '../theme';

const FPS = 30;
const W = 1080, H = 1920;
const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const ease = (t: number, a: number, b: number) => interpolate(t, [a, b], [0, 1], {...clamp, easing: Easing.inOut(Easing.cubic)});
const pop = (f: number, at: number) => spring({frame: f - at, fps: FPS, config: {damping: 16, stiffness: 110}});

type Word = {w: string; s: number; e: number};
type Shot = {t0: number; t1: number; z0: number; z1: number; fx: number; fy: number; mirror?: boolean};
type Line = {t0: number; t1: number; small?: string; big: string; img?: string};
type Scene = {t0: number; t1: number; kind: 'nature' | 'scale' | 'esther' | 'photo'; img?: string; at: Record<string, number>; text: Record<string, string>};
type Props = {video: string; seconds: number; words: Word[]; shots: Shot[]; lines: Line[]; scenes: Scene[]};

// ---------- 1. The camera: zoom and mirror per shot, his face as the centre ----------
const camAt = (shots: Shot[], t: number) => {
  const s = shots.find((x) => t >= x.t0 && t < x.t1) ?? shots[shots.length - 1];
  const k = ease(t, s.t0, s.t1);
  return {z: s.z0 + (s.z1 - s.z0) * k, fx: s.fx, fy: s.fy, mirror: !!s.mirror};
};

// ---------- 2. Corner scenes: how far his video has moved into the corner (0 full, 1 corner) ----------
const PIP = {x: 40, y: 190, w: 420, h: 746, r: 36};
const cornerAt = (scenes: Scene[], t: number) => {
  for (const s of scenes) if (t >= s.t0 - 0.1 && t <= s.t1 + 0.1) return Math.min(ease(t, s.t0, s.t0 + 0.7), 1 - ease(t, s.t1 - 0.7, s.t1));
  return 0;
};

const Footage: React.FC<{p: Props; t: number}> = ({p, t}) => {
  const cam = camAt(p.shots, t);
  const c = cornerAt(p.scenes, t);
  const x = interpolate(c, [0, 1], [0, PIP.x]), y = interpolate(c, [0, 1], [0, PIP.y]);
  const w = interpolate(c, [0, 1], [W, PIP.w]), h = interpolate(c, [0, 1], [H, PIP.h]);
  const r = interpolate(c, [0, 1], [0, PIP.r]);
  const z = cam.z * interpolate(c, [0, 1], [1, 1.25]);           // in the corner, a little closer to his face
  return (
    <div style={{position: 'absolute', left: x, top: y, width: w, height: h, borderRadius: r, overflow: 'hidden',
      boxShadow: c > 0.01 ? `0 18px 60px rgba(0,0,0,${0.45 * c})` : 'none', border: c > 0.01 ? `${4 * c}px solid ${C.yellow}` : 'none'}}>
      <div style={{position: 'absolute', left: 0, top: 0, width: '100%', height: '100%',
        transform: `scale(${z}) scaleX(${cam.mirror ? -1 : 1})`, transformOrigin: `${cam.fx * 100}% ${cam.fy * 100}%`}}>
        <OffthreadVideo src={staticFile(p.video)} muted style={{width: '100%', height: '100%', objectFit: 'cover'}} />
      </div>
    </div>
  );
};

// ---------- 3. Headroom lines (navy pill, above his head) ----------
const Headroom: React.FC<{p: Props; t: number; f: number}> = ({p, t, f}) => {
  const l = p.lines.find((x) => t >= x.t0 && t < x.t1);
  if (!l || cornerAt(p.scenes, t) > 0.01) return null;
  const a = Math.min(ease(t, l.t0, l.t0 + 0.45), 1 - ease(t, l.t1 - 0.4, l.t1));
  const up = (1 - pop(f, Math.round(l.t0 * FPS))) * 30;
  return (
    <div style={{position: 'absolute', top: 210, left: 0, width: W, display: 'flex', justifyContent: 'center', opacity: a, transform: `translateY(${up}px)`}}>
      <div style={{background: 'rgba(10,26,77,0.86)', borderRadius: 34, padding: '22px 44px 26px', maxWidth: 900, textAlign: 'center',
        boxShadow: '0 12px 40px rgba(5,11,36,0.35)', borderBottom: `5px solid ${C.yellow}`}}>
        <div style={{display: 'flex', alignItems: 'center', gap: 30}}>
          {l.img ? <Img src={staticFile(l.img)} style={{width: 230, height: 230, objectFit: 'cover', flexShrink: 0,
            borderRadius: '115px 115px 14px 14px', border: `5px solid ${C.yellow}`,
            transform: `scale(${1 + 0.05 * ease(t, l.t0, l.t1)})`}} /> : null}
          <div style={{textAlign: l.img ? 'left' : 'center'}}>
            {l.small ? <div style={{fontFamily, fontWeight: 600, fontSize: 40, color: C.textDim, marginBottom: 6}}>{l.small}</div> : null}
            <div style={{fontFamily, fontWeight: 800, fontSize: l.img ? 56 : 64, lineHeight: 1.12, color: C.white}}
              dangerouslySetInnerHTML={{__html: l.big.replace(/\*(.+?)\*/g, `<span style="color:${C.yellow}">$1</span>`)}} />
          </div>
        </div>
      </div>
    </div>
  );
};

// ---------- 4. Small SVG pieces ----------
const Person: React.FC<{x: number; y: number; s?: number; color?: string; o?: number}> = ({x, y, s = 1, color = C.white, o = 1}) => (
  <g transform={`translate(${x},${y}) scale(${s})`} opacity={o}>
    <circle cx={0} cy={-70} r={34} fill={color} />
    <path d="M-52 40 Q-52 -24 0 -24 Q52 -24 52 40 Z" fill={color} />
  </g>
);
const House: React.FC<{x: number; y: number; k: number}> = ({x, y, k}) => (
  <g transform={`translate(${x},${y}) scale(${0.6 + 0.4 * k})`} opacity={k}>
    <path d="M-70 -10 L0 -70 L70 -10" stroke={C.yellow} strokeWidth={10} fill="none" strokeLinejoin="round" strokeLinecap="round" />
    <rect x={-52} y={-14} width={104} height={80} rx={8} fill="none" stroke={C.yellow} strokeWidth={10} />
    <path d="M0 52 C-22 34 -24 18 -10 14 C-3 12 0 18 0 20 C0 18 3 12 10 14 C24 18 22 34 0 52 Z" fill={C.yellow} />
  </g>
);
const Briefcase: React.FC<{x: number; y: number; k: number}> = ({x, y, k}) => (
  <g transform={`translate(${x},${y}) scale(${0.6 + 0.4 * k})`} opacity={k}>
    <rect x={-62} y={-30} width={124} height={86} rx={12} fill="none" stroke={C.yellow} strokeWidth={10} />
    <path d="M-22 -30 V-50 H22 V-30" fill="none" stroke={C.yellow} strokeWidth={10} strokeLinejoin="round" />
    <path d="M-62 6 H62" stroke={C.yellow} strokeWidth={8} />
  </g>
);
const Crown: React.FC<{x: number; y: number; k: number}> = ({x, y, k}) => (
  <g transform={`translate(${x},${y}) scale(${0.6 + 0.4 * k})`} opacity={k}>
    <path d="M-60 30 L-66 -30 L-30 0 L0 -44 L30 0 L66 -30 L60 30 Z" fill={C.yellow} stroke={C.yellow} strokeWidth={6} strokeLinejoin="round" />
    <rect x={-60} y={36} width={120} height={14} rx={7} fill={C.yellow} />
  </g>
);
const Scroll: React.FC<{x: number; y: number; k: number; open: number}> = ({x, y, k, open}) => (
  <g transform={`translate(${x},${y})`} opacity={k}>
    <rect x={-90} y={-60 * open - 10} width={180} height={120 * open + 20} rx={10} fill="#F4E7C5" />
    {[0, 1, 2].map((i) => <rect key={i} x={-62} y={-36 * open + i * 30 * open} width={124 - i * 30} height={8} rx={4} fill="#9B8452" opacity={open} />)}
    <rect x={-104} y={-60 * open - 22} width={208} height={22} rx={11} fill={C.yellow} />
    <rect x={-104} y={60 * open} width={208} height={22} rx={11} fill={C.yellow} />
  </g>
);
// Ancient pieces (his note on v1: shapes in an ancient Jewish style): an arched frame like an old stone doorway,
// a clay oil lamp, and a gold band of the step pattern found on old stonework.
const Arch: React.FC<{x: number; y: number; w: number; h: number; k: number; src: string; t: number; t0: number}> = ({x, y, w, h, k, src, t, t0}) => (
  <div style={{position: 'absolute', left: x, top: y + (1 - k) * 30, width: w, height: h, opacity: k, borderRadius: `${w / 2}px ${w / 2}px 18px 18px`,
    overflow: 'hidden', border: `6px solid ${C.yellow}`, boxShadow: '0 18px 60px rgba(0,0,0,0.45)'}}>
    <Img src={staticFile(src)} style={{width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${1.04 + 0.06 * Math.max(0, t - t0) / 8})`}} />
  </div>
);
const Lamp: React.FC<{x: number; y: number; k: number; t: number}> = ({x, y, k, t}) => (
  <g transform={`translate(${x},${y}) scale(${0.8 + 0.2 * k})`} opacity={k}>
    <path d={`M14 -18 Q${22 + 3 * Math.sin(t * 7)} -44 ${18 + 2 * Math.sin(t * 5)} -58 Q8 -40 14 -18 Z`} fill="#FFC24B" />
    <path d="M-70 0 Q-60 26 -10 28 Q40 28 52 4 L74 -6 Q60 -14 40 -8 Q10 -16 -30 -12 Q-62 -10 -70 0 Z" fill="#B8865A" stroke={C.yellow} strokeWidth={4} />
    <ellipse cx={-14} cy={-10} rx={16} ry={5} fill="#5A3A20" />
  </g>
);
const Band: React.FC<{x: number; y: number; w: number; k: number}> = ({x, y, w, k}) => {
  const n = Math.floor(w / 36); let d = `M${x} ${y}`;
  for (let i = 0; i < n; i++) { const a = x + i * 36; d += ` H${a + 12} V${y - 14} H${a + 24} V${y} H${a + 36}`; }
  return <path d={d} stroke={C.yellow} strokeWidth={4} fill="none" strokeDasharray={w * 2} strokeDashoffset={w * 2 * (1 - k)} />;
};
const Label: React.FC<{x: number; y: number; k: number; t: string; size?: number; color?: string; w?: number}> = ({x, y, k, t, size = 44, color = C.white, w = 480}) => (
  <foreignObject x={x - w / 2} y={y} width={w} height={size * 4.6} opacity={k}>
    <div style={{fontFamily, fontWeight: 700, fontSize: size, lineHeight: 1.18, color, textAlign: 'center', transform: `translateY(${(1 - k) * 16}px)`}}>{t}</div>
  </foreignObject>
);

// ---------- 5. The corner scenes (drawn in the space beside and below his video) ----------
const SceneArt: React.FC<{s: Scene; t: number}> = ({s, t}) => {
  const A = (k: string, d = 0.6) => ease(t, s.at[k] ?? s.t0, (s.at[k] ?? s.t0) + d);
  const T = s.text;
  const head = (
    <foreignObject x={500} y={250} width={540} height={300} opacity={A('head')}>
      <div style={{fontFamily, fontWeight: 800, fontSize: 58, lineHeight: 1.12, color: C.white}}
        dangerouslySetInnerHTML={{__html: T.head.replace(/\*(.+?)\*/g, `<span style="color:${C.yellow}">$1</span>`)}} />
    </foreignObject>
  );
  if (s.kind === 'nature') {
    const both = A('both');
    return (
      <svg width={W} height={H} style={{position: 'absolute'}}>
        {head}
        <g transform="translate(0,0)">
          <Person x={290} y={1090} s={1.2} o={A('a')} />
          <House x={290} y={1235} k={A('a')} />
          <Label x={290} y={1315} k={A('a')} t={T.a} />
          <Person x={790} y={1090} s={1.2} o={A('b')} color={C.blueSoft} />
          <Briefcase x={790} y={1235} k={A('b')} />
          <Label x={790} y={1315} k={A('b')} t={T.b} />
          <path d="M440 1070 C520 1000 560 1000 640 1070" stroke={C.yellow} strokeWidth={8} fill="none" strokeLinecap="round"
            strokeDasharray={300} strokeDashoffset={300 * (1 - both)} />
          <Label x={540} y={1430} k={both} t={T.both} color={C.yellow} size={48} w={600} />
        </g>
      </svg>
    );
  }
  if (s.kind === 'scale') {
    const tip = ease(t, s.at.tip, s.at.tip + 1.6);
    const ang = 11 * tip;                                   // the competence side (right) goes down
    const chips = (T.chips || '').split('|');
    return (
      <svg width={W} height={H} style={{position: 'absolute'}}>
        {head}
        <g opacity={A('scale')}>
          <path d="M540 1470 V1070" stroke={C.white} strokeWidth={12} strokeLinecap="round" />
          <path d="M440 1470 H640" stroke={C.white} strokeWidth={14} strokeLinecap="round" />
          <g transform={`rotate(${ang} 540 1070)`}>
            <path d="M220 1070 H860" stroke={C.yellow} strokeWidth={12} strokeLinecap="round" />
            {[[220, T.left, C.textDim], [860, T.right, C.yellow]].map(([x, lab, col], i) => (
              <g key={i} transform={`rotate(${-ang} ${x} 1070)`}>
                <path d={`M${x} 1070 L${+x - 90} 1210 M${x} 1070 L${+x + 90} 1210`} stroke={C.white} strokeWidth={4} />
                <path d={`M${+x - 120} 1210 Q${x} 1275 ${+x + 120} 1210 Z`} fill={col as string} opacity={0.95} />
                <Label x={+x} y={1275} k={1} t={lab as string} size={46} color={col as string} w={360} />
              </g>
            ))}
          </g>
        </g>
        {chips.map((c, i) => {
          const k = ease(t, s.at.chips + i * 0.7, s.at.chips + i * 0.7 + 0.5);
          return (
            <g key={i} opacity={k} transform={`translate(${770},${520 + i * 110 + (1 - k) * 20})`}>
              <rect x={-150} y={0} width={300} height={74} rx={37} fill="rgba(43,107,255,0.35)" stroke={C.blueSoft} strokeWidth={3} />
              <Label x={0} y={12} k={1} t={c} size={38} w={300} />
            </g>
          );
        })}
      </svg>
    );
  }
  if (s.kind === 'photo') {
    // a picture in an arched frame beside his video; the heading and lines under them
    const tog = s.at.together ? ease(t, s.at.together, s.at.together + 1.2) : 0;
    const out1 = s.at.together ? ease(t, s.at.together, s.at.together + 0.45) : 0;          // the old line leaves first
    const in2 = s.at.together ? ease(t, s.at.together + 0.5, s.at.together + 1.0) : 0;      // then the new one comes in
    const rolesK = s.at.roles ? A('roles') : 0;
    const lx = 330 + 40 * tog, rx = 750 - 40 * tog;
    return (
      <AbsoluteFill>
        <Arch x={500} y={190} w={540} h={746} k={A('img', 0.8)} src={s.img as string} t={t} t0={s.t0} />
        <svg width={W} height={H} style={{position: 'absolute'}}>
          <foreignObject x={60} y={975} width={960} height={140} opacity={A('head')}>
            <div style={{fontFamily, fontWeight: 800, fontSize: 70, lineHeight: 1.1, color: C.white, textAlign: 'center'}}
              dangerouslySetInnerHTML={{__html: T.head.replace(/\*(.+?)\*/g, `<span style="color:${C.yellow}">$1</span>`)}} />
          </foreignObject>
          <Band x={200} y={1112} w={680} k={A('head', 1.2)} />
          {T.lamp ? <Lamp x={540} y={1430} k={A('lamp')} t={t} /> : null}
          <Label x={540} y={1150} k={A('line') * (1 - rolesK)} t={T.line} size={52} w={940} color={C.textDim} />
          {s.at.roles ? (
            <g opacity={rolesK}>
              <Label x={lx} y={1150} k={rolesK} t="Esther" size={52} color={C.yellow} w={360} />
              <Label x={rx} y={1150} k={rolesK} t="Mordecai" size={52} color={C.yellow} w={360} />
              <path d={`M${lx + 100} 1185 H${rx - 140}`} stroke={C.yellow} strokeWidth={6} strokeLinecap="round" opacity={tog} />
              <Label x={540} y={1250} k={rolesK * (1 - out1)} t={T.roles} size={54} w={940} />
              <Label x={540} y={1250} k={in2} t={T.together} size={54} w={940} color={C.yellow} />
            </g>
          ) : null}
        </svg>
      </AbsoluteFill>
    );
  }
  // esther: two roles, then together
  const tog = ease(t, s.at.together, s.at.together + 1.2);
  const lx = 300 + 60 * tog, rx = 780 - 60 * tog;
  const lines = (txt: string, x: number, y: number, k: number) => <Label x={x} y={y} k={k} t={txt} size={38} w={400} color={C.textDim} />;
  return (
    <svg width={W} height={H} style={{position: 'absolute'}}>
      {head}
      <g opacity={A('esther')}>
        <Crown x={lx} y={1060} k={A('esther')} />
        <Label x={lx} y={1130} k={A('esther')} t="Esther" size={56} color={C.yellow} w={420} />
        {lines(T.esther, lx, 1215, A('esther2') * (1 - tog))}
      </g>
      <g opacity={A('mordecai')}>
        <Person x={rx - 60} y={1090} s={0.62} color={C.blueSoft} />
        <Person x={rx + 60} y={1090} s={0.62} color={C.blueSoft} />
        <Person x={rx} y={1070} s={0.8} />
        <Label x={rx} y={1130} k={A('mordecai')} t="Mordecai" size={56} color={C.yellow} w={420} />
        {lines(T.mordecai, rx, 1215, A('mordecai') * (1 - tog))}
      </g>
      <Label x={540} y={1300} k={A('roles') * (1 - tog)} t={T.roles} size={52} w={900} />
      <g opacity={tog}>
        <path d={`M${lx + 110} 1060 H${rx - 110}`} stroke={C.yellow} strokeWidth={8} strokeLinecap="round" />
        <Label x={540} y={1300} k={tog} t={T.together} size={52} color={C.yellow} w={900} />
      </g>
    </svg>
  );
};

// ---------- 6. Captions: 1 to 3 words, the word being said in yellow, low on the screen ----------
const groups = (words: Word[]) => {
  const out: Word[][] = []; let cur: Word[] = [];
  words.forEach((w, i) => {
    cur.push(w);
    const nx = words[i + 1];
    if (cur.length >= 3 || /[.,?!]$/.test(w.w) || (nx && nx.s - w.e > 0.35) || !nx) { out.push(cur); cur = []; }
  });
  return out;
};
const Captions: React.FC<{p: Props; t: number; G: Word[][]}> = ({p, t, G}) => {
  const i = G.findIndex((g, k) => t >= g[0].s - 0.05 && t < (G[k + 1] ? Math.min(G[k + 1][0].s - 0.05, g[g.length - 1].e + 0.6) : g[g.length - 1].e + 0.8));
  if (i < 0) return null;
  const g = G[i]; const k = Math.min(1, (t - g[0].s + 0.05) / 0.12);
  let cur = 0; g.forEach((w, j) => { if (t >= w.s - 0.03) cur = j; });   // ONE word lit: the last one that has started
  return (
    <div style={{position: 'absolute', top: 1500, left: 90, width: 900, textAlign: 'center', opacity: k, transform: `scale(${0.94 + 0.06 * k})`}}>
      <span style={{fontFamily, fontWeight: 800, fontSize: 78, lineHeight: 1.15,
        textShadow: '0 4px 0 #050B24, 0 0 18px rgba(5,11,36,0.85), 3px 3px 0 #050B24, -3px -3px 0 #050B24, 3px -3px 0 #050B24, -3px 3px 0 #050B24'}}>
        {g.map((w, j) => (
          <span key={j} style={{color: j === cur ? C.yellow : C.white}}>{w.w.replace(/[.,?!]$/, '')}{j < g.length - 1 ? ' ' : ''}</span>
        ))}
      </span>
    </div>
  );
};

// ---------- 7. The whole video ----------
const Talk: React.FC<Props> = (p) => {
  const f = useCurrentFrame(); const t = f / FPS;
  const G = React.useMemo(() => groups(p.words), [p.words]);
  const c = cornerAt(p.scenes, t);
  const sc = p.scenes.find((s) => t >= s.t0 && t <= s.t1);
  return (
    <AbsoluteFill style={{background: `linear-gradient(165deg, ${C.navyDeep}, ${C.navy} 55%, #12307e)`}}>
      <Footage p={p} t={t} />
      {sc ? <AbsoluteFill style={{opacity: c}}><SceneArt s={sc} t={t} /></AbsoluteFill> : null}
      <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,0) 72%, rgba(5,11,36,0.38) 100%)', opacity: 1 - c}} />
      <Headroom p={p} t={t} f={f} />
      <Captions p={p} t={t} G={G} />
    </AbsoluteFill>
  );
};

const EMPTY: Props = {video: 'talk_base.mp4', seconds: 10, words: [], shots: [{t0: 0, t1: 1e9, z0: 1, z1: 1.05, fx: 0.5, fy: 0.5}], lines: [], scenes: []};
const Root: React.FC = () => (
  <Composition id="Talk" component={Talk as any} fps={FPS} width={W} height={H} durationInFrames={300} defaultProps={EMPTY}
    calculateMetadata={({props}) => ({durationInFrames: Math.round((props as Props).seconds * FPS)})} />
);
registerRoot(Root);
