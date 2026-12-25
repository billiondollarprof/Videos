# Paper people

A short, loud, no-talking video: AI-made people cut out like paper, crayon drawings, every cut on the beat. First used 2026-12-25 (36.6 s, 1920x1080, whole render about 65 s on 4 cores).

1. `vid.py name "words" 3 seed`: words to a moving person on a plain white studio (LTX-Video, Hugging Face free account). About 8 clips of 2 to 3 s used the whole day's quota. Ask for black clothes and "whole body in frame".
2. `prep.py name`: finds the person in every frame. `style.py name [p]`: crayon paper cut-out. `p` keeps the things they touch (desk, boxes).
3. `song.py`: joins the song on a bar line. Measure the beat first; a loop of it is the clock for everything.
4. `kit.py`: the drawing tools. `scenes.py`: the scenes, timed in beats.
5. `go.py look sheet.jpg 0 3.5 8`: stills at those beats. `go.py part 6`: render one scene. `join.sh`: join. A change means redoing one scene, never the whole video.

Learnt the hard way:
- AI faces smear when a person stands up or turns. Look at every frame of a clip and stop before it.
- A person climbing on the spot never matches moving stairs. Use a slope and put the lowest shoe on it in each frame (`foot`).
- The same place twice in a row with people jumping looks like a fault. Change the paper colour.
- A key line needs at least 0.7 s after it lands.
- Songs, clips and finished videos stay in `projects/`, never here.

Version 2 (2026-12-25, 50.3 s):
- `song.py` plays both parts of the song whole and repeats only the opening beat, before the singing, to fill the time. It also adds our own sounds from `sfx/`, and lowers the music 7 dB under the voice.
- `voice_line.py`: the deep advert voice. Say the line in one flow at about 3 words a second, never sentence by sentence with stops. The group name is its own take, slower, 4.5 dB louder, and the music drops further under it. Do not stretch a word to slow it: "Ahead" broke into "a head". Listen again with the music on. Kokoro (open, Apache 2.0, runs here, no account), voice `am_onyx`, the lowest of six at about 89 Hz. Never used in place of Anthony's own voice.
- Text needs time: about 1.5 s after the last word of a line lands.
- Playing a lift backwards looks like the work was undone. Hold the last good frame.
