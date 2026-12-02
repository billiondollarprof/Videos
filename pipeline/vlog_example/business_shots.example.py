# Shot list, business video 1 ("Solving business problems"), version 1. Every shot starts on a CAPTION WORD
# number (caps_raw.json), never a time. Face shots play work/face_cut.mp4, which already runs on the finished
# timeline (so ss = the shot's start). Photo stacks: his furniture reference. No flash anywhere (his note).
import json
CAPS = json.load(open("caps_raw.json"))
def S(i): return CAPS[i]["s"]
FACE = "work/face_cut.mp4"; SX = "assets/stellaxafe_screen.mp4"
SX_CROP = (0.0, 0.115, 1.0, 0.925)                 # the status bar and the browser bar cut off
G = {k: f"assets/gen_{k}.jpg" for k in ("hospital", "hotel", "power", "developer", "owner")}
SH = []
_lv = [0]
LEVELS = [(1.0, 0.5, 0.5), (1.32, 0.5, 0.36), (1.16, 0.5, 0.42), (1.5, 0.5, 0.33)]   # wide (desk and iPad), close, mid, very close
def face(word, lead=0.0):
    z, fx, fy = LEVELS[_lv[0] % len(LEVELS)]; _lv[0] += 1
    t0 = S(word) - lead
    SH.append(dict(t0=t0, kind="clip", file=FACE, ss=t0, path=[(0, z, fx, fy), (1, z * 1.025, fx, fy)], drift=False))   # v2: steady framing, a tiny push only
def face_t(t0):
    z, fx, fy = LEVELS[_lv[0] % len(LEVELS)]; _lv[0] += 1
    SH.append(dict(t0=t0, kind="clip", file=FACE, ss=t0, path=[(0, z, fx, fy), (1, z * 1.025, fx, fy)], drift=False))   # v2: steady framing, a tiny push only
def react(word, name, dur, after=True):
    # a reaction from clip library 2, full screen, silent (his voice carries on), the source's own caption cropped off
    t0 = (CAPS[word]["e"] + 0.02) if after else S(word) - 0.05
    SH.append(dict(t0=t0, kind="clip", file=f"work/cliplib/{name}.mp4", ss=0.0, crop=(0.0, 0.0, 1.0, 0.75), z0=1.08, z1=1.15, fx=0.5, fy=0.45))
    face_t(t0 + dur)
def photo(word, f, zin=True, lead=0.05, flash=False):
    # a full-screen picture: it zooms in (or out) and floats a little (his note on v1: mix full screens with stacks)
    t0 = S(word) - lead
    SH.append(dict(t0=t0, kind="photo", file=f, z0=1.0 if zin else 1.25, z1=1.25 if zin else 1.0, fx0=0.5, fx1=0.52, fy0=0.45, fy1=0.42, flash=flash))
def stack(word, photos, lead=0.05):
    t0 = S(word) - lead
    SH.append(dict(t0=t0, kind="stack", photos=[(f, S(w) - 0.05 if w is not None else t0) for f, w in photos]))
def screen_clip(word, ss, lead=0.05, z0=1.0, z1=1.12, fy=0.4, speed=1.0, flash=False):
    t0 = S(word) - lead
    SH.append(dict(t0=t0, kind="clip", file=SX, ss=ss, speed=speed, crop=SX_CROP, z0=z0, z1=z1, fx=0.5, fy=fy, flash=flash))

face(0)
face(13)
stack(19, [(G["hospital"], None), (G["hotel"], 23), (G["power"], 28)])          # "mainly from hospitals to hotels to businesses in the power sector"
face(30)
face(44)
photo(50, G["developer"])                                             # "a developer who only mastered Python"
face(59)
face(67)
photo(80, G["owner"], zin=False)                               # "but to understand the problem" (the same picture twice: his idea)
face(89)
face(100)
face(118)
photo(124, G["hotel"])      # "meet businesses to discover which issue, which problem"
face(135)
face(148)
face(165)
face(176)
face(189)
face(201)
screen_clip(213, 6.0, speed=0.5, flash=True)                                                           # "I built an AI platform called StellaXafe"
stack(229, [(G["hospital"], None), (G["power"], 238), (G["owner"], 240)])      # "medical sector, power sector, law agency"
face(242)
face(256)
screen_clip(280, 22.0, fy=0.45)                                                 # "a secured environment inside your own system" (the admin side)
face(291)
face(304)
screen_clip(324, 27.4, z0=1.0, z1=1.1)                                         # "your employees, even though they don't know how to write prompts"
face(344)
face(359)
face(370)
photo(386, G["owner"])                                                # "a company reached out to me"
face(397)
face(416)
stack(433, [(G["owner"], None), (G["hotel"], 439), (G["owner"], 441)])          # "we had the conversations over and over"
face(442)
face(459)
face(471)
face(487)
face(498)
face(522)
face(537)
face(559)
react(49, "man_laughing_omo", 0.9)                 # "AI has democratized everything." -> amazement
react(117, "girl_side_eye", 0.7)                   # "...a problem that you are imagining in your head?" -> doubt
react(416, "man_thinking_chin", 1.2, after=False)  # "How are we now going to integrate these things..." -> thinking hard
react(458, "office_man_yes_yes", 1.0)                 # "...and we have a solution." -> excited yes
react(541, "crowd_cheering", 0.7)                 # "I'm open for contracts, always." -> a win
LENGTH = CAPS[-1]["e"] + 0.8
SH[0]["flash"] = True; SH[[i for i, x in enumerate(SH) if x["kind"] == "clip" and x["file"] == FACE][-1]]["flash"] = True
SHOTS = SH
CAPTIONS = "kinetic+marker"
CAPTION_BOTTOM = 1560
MARKER_Y = 1340
HARD_CUTS = True
CAPTION_Y = 1180
CAPTION_KEYS = {42: ("EASY PART", ""), 84: ("THE PROBLEM", ""), 178: ("MAINTAIN", "and monitor"), 219: ("STELLAXAFE", "private AI"),
                309: ("NOT USED TO TRAIN", "the AI model"), 473: ("A SOLUTION", "the next big thing"), 540: ("OPEN FOR CONTRACTS", "always")}
SFX_STYLE = "shutter"
SOUND_CLIPS = []
