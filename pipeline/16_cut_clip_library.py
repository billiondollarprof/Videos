# ============================================================
# 16 CUT CLIP LIBRARY: cut the Nollywood / Nigerian reaction moments out of his reference videos into named clips (his decision,
# 2026-12-02: these are free to reuse in Nigeria). American TV and film inserts are NOT taken.
# Use : from the project folder, with the reference videos in refs/ (names in clips/CATALOGUE.md, Library 2)
# ============================================================
import subprocess, json
CLIPS = [  # name, source, start, end, what you see
 ("woman_headscarf_laughing", "kagan_caring", 19.0, 19.7, "older woman in a headscarf laughing warmly"),
 ("aki_crying_protest", "kagan_caring", 22.35, 22.95, "Aki crying and protesting"),
 ("white_hat_man_grin", "kagan_caring", 30.15, 30.8, "man in a white bucket hat grinning slyly"),
 ("man_close_not_true", "kagan_caring", 36.15, 36.85, "man very close to camera, unconvinced: 'Not true'"),
 ("girl_side_eye", "kagan_caring", 37.75, 38.45, "young woman turning, side-eye"),
 ("cap_glasses_man_amused", "kagan_caring", 43.75, 44.7, "older man in a striped cap and glasses, amused"),
 ("crowd_cheering", "kagan_caring", 65.55, 66.25, "a crowd of young men cheering, one shouting"),
 ("blue_shirt_man_laughing", "kagan_caring", 86.15, 86.75, "man in a blue shirt laughing outdoors"),
 ("boy_crying_laughing", "kagan_caring", 96.95, 98.2, "small boy in a checked shirt crying then laughing"),
 ("crowd_shocked", "kagan_caring", 104.55, 105.5, "a crowd looking shocked at the camera"),
 ("pawpaw_unimpressed", "kagan_caring", 129.75, 131.8, "Pawpaw close-up, lips pushed out, unimpressed"),
 ("aki_pouting_long", "kagan_caring", 174.15, 177.6, "Aki pouting, sulking, long hold"),
 ("chief_red_beads", "kagan_caring", 181.75, 182.8, "chief in red beads and blue attire, outdoors"),
 ("man_thinking_chin", "kagan_good_to_great", 79.75, 82.7, "man with hand on chin, thinking hard"),
 ("crowd_listening", "kagan_good_to_great", 100.95, 101.9, "crowd of young men listening"),
 ("cap_glasses_man_talking", "kagan_good_to_great", 114.15, 115.0, "older man in a striped cap and glasses talking"),
 ("man_laughing_omo", "kagan_good_to_great", 136.55, 137.7, "man laughing hard: 'Omo...'"),
 ("ankara_man_reacting", "kagan_good_to_great", 170.95, 171.75, "man in ankara reacting"),
 ("kid_talking_close", "kagan_good_to_great", 178.15, 178.8, "small kid talking close to camera"),
 ("man_laughing_head_back", "kagan_good_to_great", 223.35, 224.3, "man laughing with his head thrown back"),
 ("girl_okay", "kagan_good_to_great", 289.75, 290.45, "girl looking down: 'Okay.'"),
 ("young_man_laughing_aye", "kagan_good_to_great", 363.55, 364.2, "young man laughing: 'Aye aye'"),
 ("white_hat_man_smile_2", "great_editing_01", 8.7, 9.5, "man in a white bucket hat smiling (another take)"),
 ("pawpaw_sulking", "great_editing_01", 31.1, 34.6, "Pawpaw sulking, long hold"),
 ("girl_okay_2", "great_editing_01", 47.1, 48.2, "young girl close to camera: 'Okay.'"),
]
out = []
for name, src, a, b, desc in CLIPS:
    f = f"work/cliplib/{name}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-to", str(b), "-i", f"refs/{src}.mp4", "-c:v", "libx264", "-crf", "18", "-preset", "fast", "-c:a", "aac", "-b:a", "128k", f])
    out.append(dict(name=name, source=src, start=a, end=b, seconds=round(b - a, 2), what=desc))
json.dump(out, open("work/cliplib/index.json", "w"), indent=1)
print(len(out), "clips")
