# EXAMPLE (the hospital vlog, version 3, the one he posted). Copy to projects/<name>/vlog_shots.py. The word numbers refer to THAT script.txt:
# make a new list for a new video. Shot kinds: photo, clip, screen, wide, phone, phonevid, tv (see pipeline/vlog_render.py).
# The shot list for the hospital vlog (voiceover video 2), version 2 (his notes of 2026-11-27: more pictures, screens FULL SCREEN, pages
# that zoom in and out, photos that move, generated pictures for "building my own software", a name board painted out cleanly).
# Every shot starts on a WORD of script.txt (its number in caps_raw.json), never on a time. Offsets are seconds after the shot's start.
# T() adds the 2.4 s gap where a clip's own sound plays. Never name the hospital here or on screen.
import json
CAPS = json.load(open("caps_raw.json")); TL = json.load(open("timeline.json")); T_INS, G = TL["T_INS"], TL["G"]
def T(t): return round(t + (G if t >= T_INS - 0.05 else 0.0), 3)     # the same rule prep_timeline.py uses for the captions
def S(i): return CAPS[i]["s"]                          # when script word i starts (cut-voice time)

# name boards (their own four corners, normalised) are painted out; number plates get a small soft blur
BOARD1 = [(440 / 2000, 399 / 1500), (774 / 2000, 438 / 1500), (774 / 2000, 478 / 1500), (440 / 2000, 437 / 1500)]     # IMG_4001: the board's own four corners
BOARD2 = [(419 / 2000, 469 / 1500), (738 / 2000, 512 / 1500), (738 / 2000, 549 / 1500), (419 / 2000, 507 / 1500)]     # IMG_4002
PLATE = (0.0, 0.80, 0.05, 0.87); PLATE2 = (0.015, 0.875, 0.075, 0.94)
SH = []
def add(word, kind, lead=0.0, **kw):
    t0 = S(word) - lead
    if "screens" in kw: kw["screens"] = [(f, T(t0 + off), tap) for f, off, tap in kw["screens"]]
    SH.append(dict(t0=T(t0), kind=kind, **kw))
RP = "raw/RPReplay.mp4"; REC = (0.0, 0.105, 1.0, 0.925); SHOT = (0.0, 0.092, 1.0, 0.925)      # status bar and browser bars cropped off
ZIO = lambda z, fx=0.5, fy=0.35: dict(path=[(0, 1.0, fx, fy), (0.5, z, fx, fy - 0.08), (1, 1.0, fx, fy)])        # zoom in, then back out
def ph(f, z0=1.0, z1=1.26, fx0=0.5, fx1=0.5, fy0=0.5, fy1=0.5, **kw): return dict(file=f, z0=z0, z1=z1, fx0=fx0, fx1=fx1, fy0=fy0, fy1=fy1, **kw)

# 1. The opening and the first sentences
add(0,   "photo", **ph("assets/IMG_4001.jpg", 1.0, 1.28, 0.30, 0.42, 0.45, 0.42, erase=[BOARD1], blur=[PLATE]), kicker="MY FIRST CLIENT", kt=0.7, kend=3.1, flash=True)
add(8,   "photo", **ph("assets/IMG_4002.jpg", 1.25, 1.0, 0.35, 0.40, 0.55, 0.5, erase=[BOARD2], blur=[PLATE2]))                     # "journey into software ... landed my first client"
# 2. Building his own software: generated pictures
add(19,  "photo", **ph("assets/gen_forex_chart.jpg", 1.0, 1.32, 0.45, 0.78, 0.7, 0.32), kicker="QUITTING FOREX", kt=0.6, kend=3.0)         # "Few months after quitting Forex trading," (a trading screen)
add(25,  "photo", **ph("assets/gen_dev_night.jpg", 1.0, 1.25, 0.35, 0.42, 0.55, 0.62))                                             # "I decided to focus fully on building software"
add(33,  "photo", **ph("assets/gen_typing.jpg", 1.25, 1.0, 0.45, 0.55, 0.55, 0.4))                                                 # "solutions for businesses."
add(36,  "photo", **ph("assets/gen_desk.jpg", 1.0, 1.3, 0.62, 0.55, 0.30, 0.35), kicker="3 SOFTWARES OF MY OWN", kt=1.9, kend=3.7)  # "I started by building for myself first. I built about three"
# 3. The hospital
add(50,  "photo", **ph("assets/IMG_4003.jpg", 1.0, 1.25, 0.62, 0.55, 0.5, 0.5, blur=[(0.03, 0.5, 0.33, 1.0)]), kicker="A HOSPITAL PITCH", kt=1.5, kend=4.4)   # "fast forward ... very big opportunity"
add(64,  "photo", **ph("assets/IMG_4006.jpg", 1.0, 1.28, 0.5, 0.55, 0.5, 0.55))                                                    # "I visited a hospital with the intention of"
add(72,  "photo", **ph("assets/IMG_4005.jpg", 1.1, 1.3, 0.35, 0.6, 0.55, 0.5))                                                      # "pitching a patient follow-up system"
add(77,  "photo", **ph("assets/IMG_3998.jpg", 1.0, 1.28, 0.55, 0.45, 0.45, 0.55))                                                  # "But then something interesting happened"
add(85,  "photo", **ph("assets/IMG_4014.jpg", 1.0, 1.25, 0.5, 0.55, 0.45, 0.5), lead=0.0)                                           # "speaking to the director" ... "Even in the middle of it already"
add(96,  "photo", **ph("assets/IMG_4014.jpg", 1.3, 1.05, 0.35, 0.45, 0.55, 0.5))                                                   # "he stopped me and asked if I could"
add(104, "screen", screens=[("assets/appf_home_admin.jpg", 0.0, None)], kicker="A HOSPITAL SYSTEM?", kt=0.2, kend=3.0)             # "build them a hospital operation system."
add(110, "photo", **ph("assets/IMG_3997.jpg", 1.0, 1.3, 0.4, 0.45, 0.4, 0.45))                                                      # "And I didn't just say yes."
add(116, "photo", **ph("assets/gen_typing.jpg", 1.0, 1.3, 0.7, 0.4, 0.45, 0.6), kicker="NOT BUILT YET", kt=0.2, kend=2.4)          # "I had not built it at the time, but because of the experience"
add(132, "photo", **ph("assets/gen_desk.jpg", 1.25, 1.0, 0.35, 0.5, 0.45, 0.5))                                                    # "building other softwares,"
add(135, "screen", screens=[("assets/IMG_1510.jpg", 0.0, None)], crop=SHOT, **ZIO(1.4, 0.5, 0.3), kicker="AMARA", kt=0.1, kend=1.9)  # "especially my platform Amara,"
add(139, "screen", screens=[("assets/IMG_1509.jpg", 0.0, None)], crop=SHOT, **ZIO(1.35, 0.5, 0.3), kicker="STELLAXAFE", kt=0.1, kend=2.9)  # "my AI platform, StellaXafe.com." (the screenshot: it shows it is an AI platform)
add(143, "clip", file="raw/IMG_4015.MOV", ss=0.6, z0=1.0, z1=1.14, fx=0.5, fy=0.45)                                                 # "I said yes. And then we discussed."
# 4. The walkthrough, full screen
add(150, "screen", screens=[("assets/appf_login.jpg", 0.0, None), ("assets/appf_home_frontdesk.jpg", 3.0, (0.5, 0.78)), ("assets/appf_patients.jpg", 5.4, (0.5, 0.3)),
                            ("assets/appf_patient_file.jpg", 8.6, (0.5, 0.36)), ("assets/appf_prescribe.jpg", 9.3, (0.85, 0.12))], kicker="48 HOURS", kt=3.1, kend=4.8)
SH.append(dict(t0=T_INS, kind="clip", file="raw/IMG_4016.MOV", ss=0.0, z0=1.0, z1=1.06, fx=0.5, fy=0.5))                           # the clip's own sound plays here
# 5. Skeptical, then the contract
add(178, "photo", **ph("assets/IMG_4010.jpg", 1.0, 1.28, 0.6, 0.5, 0.45, 0.5), kicker="SKEPTICAL", kt=0.2, kend=1.3)               # "They were a little bit skeptical."
add(184, "photo", **ph("assets/IMG_4002.jpg", 1.0, 1.25, 0.5, 0.38, 0.5, 0.5, erase=[BOARD2], blur=[PLATE2]), kicker="TWO WEEKS LATER", kt=0.2, kend=2.1)
add(189, "photo", **ph("assets/IMG_4009.jpg", 1.0, 1.28, 0.5, 0.55, 0.5, 0.5), kicker="CONTRACT SIGNED", kt=1.8, kend=2.8, flash=True)
add(198, "photo", **ph("assets/IMG_4014.jpg", 1.3, 1.0, 0.5, 0.45, 0.5, 0.45), kicker="MY FIRST CONTRACT", kt=0.8, kend=3.4, flash=True)
# 6. What he learned: building for himself (generated pictures and his products)
add(207, "clip", file=RP, ss=1.0, crop=REC, z0=1.0, z1=1.07)                                                                       # "One of my biggest takeaways ... building those softwares myself ... trying to build software as a service" (its own screen record, played once, straight through)
add(237, "photo", **ph("assets/IMG_4008.jpg", 1.0, 1.28, 0.5, 0.55, 0.5, 0.55))                                                    # "I was actually gaining some real experiences"
add(244, "screen", screens=[("assets/appf_home_admin.jpg", 0.0, None), ("assets/appf_patients.jpg", 1.7, (0.5, 0.2))])             # "building real stuff that businesses use"
add(252, "screen", screens=[("assets/IMG_1510.jpg", 0.0, None)], crop=SHOT, **ZIO(1.45, 0.5, 0.3), kicker="AMARA FOR HOTELS", kt=0.2, kend=3.0)   # "Amara for hotels ... unhappy guests"
add(274, "wide", file="assets/amara_tv.jpg", path=[(0, 1.0, 0.5, 0.5), (0.5, 1.22, 0.5, 0.5), (1, 1.0, 0.5, 0.5)], kicker="THE TV DISPLAY", kt=0.2, kend=3.0, ky=300)   # "improve the experience of the customer like the TV display."
add(287, "clip", file=RP, ss=22.0, crop=REC, z0=1.0, z1=1.1, kicker="STELLAXAFE", kt=0.2, kend=3.2)                                # "StellaXafe is solving security issues in the AI space."
# 7. Deployed, training, mobile, logins
add(296, "photo", **ph("assets/IMG_4008.jpg", 1.25, 1.0, 0.45, 0.5, 0.45, 0.5), kicker="DEPLOYED", kt=0.9, kend=3.3)            # "So after the build, we actually deployed the system"
add(308, "clip", file="raw/IMG_4015.MOV", ss=1.2, z0=1.0, z1=1.14, fx=0.5, fy=0.45, kicker="TRAINING THE STAFF", kt=0.2, kend=1.6) # "I had to train the staff because it's"
add(316, "photo", **ph("assets/IMG_3997.jpg", 1.3, 1.0, 0.4, 0.5, 0.5, 0.5))                                                      # "the first time they are moving from papers to computer."
add(326, "screen", screens=[("assets/appf_home_frontdesk.jpg", 0.0, None), ("assets/appf_patients.jpg", 2.8, (0.3, 0.2))], kicker="ON YOUR PHONE", kt=0.2, kend=5.0)
add(345, "screen", screens=[("assets/appf_login.jpg", 0.0, None), ("assets/appf_invite.jpg", 2.3, (0.5, 0.75)), ("assets/appf_home_admin.jpg", 4.3, (0.6, 0.12))], kicker="THEIR OWN LOGIN", kt=0.2, kend=3.0)
add(366, "screen", screens=[("assets/appf_activity.jpg", 0.0, None)], kicker="EVERY ACTION IS TRACKED", kt=0.3, kend=6.3)           # "quite very secure. You get to tell what someone did"
# 8. The ending
add(390, "clip", file="raw/IMG_4016.MOV", ss=49.6, z0=1.0, z1=1.1, fx=0.5, fy=0.45)                                                 # "The fact that the experience taught me something" (his face)
add(398, "photo", **ph("assets/IMG_4014.jpg", 1.3, 1.0, 0.45, 0.5, 0.45, 0.5), kicker="THE SKILL IS THE THING", kt=0.2, kend=2.9)
add(405, "photo", **ph("assets/IMG_4007.jpg", 1.0, 1.28, 0.5, 0.5, 0.5, 0.55, blur=[(0.32, 0.35, 0.51, 0.52)], blur_strength=0.25))      # her face: a LIGHT blur                                                     # "Because as it is right now,"
add(411, "photo", **ph("assets/IMG_4011.jpg", 1.0, 1.28, 0.6, 0.5, 0.5, 0.5))                                                      # "I can look at any business, doesn't matter the sector,"
add(421, "clip", file="raw/IMG_4016.MOV", ss=36.0, z0=1.0, z1=1.12, fx=0.5, fy=0.5)                                                # "and then provide solution, not just to provide solution"
add(433, "photo", **ph("assets/IMG_4005.jpg", 1.3, 1.0, 0.5, 0.45, 0.5, 0.5))                                                      # "but also a good solution to help a business run better."
add(441, "screen", screens=[("assets/IMG_1509.jpg", 0.0, None)], crop=SHOT, **ZIO(1.4, 0.5, 0.3), kicker="WORK WITH ME", kt=0.1, kend=4.5, flash=True)   # "So if you want to work with me"
LENGTH = T(CAPS[-1]["e"]) + 1.0
SHOTS = SH

# Sound: a clip's own sound plays inside the voice gap (file, start in the clip, length, boost in dB)
SOUND_CLIPS = [dict(t=T_INS, file="raw/IMG_4016.MOV", ss=0.0, dur=2.4, gain=9.0)]
