# Videos

How Anthony Nwobosi's videos get edited by an AI agent: the rules, the skills and the
scripts. Vertical first (TikTok, YouTube Shorts, Instagram Reels).

- `CLAUDE.md`: the rules. Every agent reads it first.
- `LESSONS.md`: every note Anthony has given, and where it became a rule.
- `.claude/skills/`: one skill per job. `vertical-edit` runs a whole edit.
- `pipeline/`: the scripts, numbered in the order they run, the Remotion layout, `setup.sh` for a
  fresh session, and `build_all.sh` / `finish_all.sh`. `vlog_render.py` and `vlog_mix.py` draw and mix a voiceover vlog (cached,
  all cores); `vlog_example/` holds the project steps around them.
- `docs/`: `WEEK-SUMMARY-2026-11-25-to-12-01.md` (last week in full), `CAPTION-IDEAS.md` (the caption ideas bank and the log of what each video used) and `ROOM-REPLACE-PLAN.md`.
- `HANDOVER.md`: where the work stands. Read it first when you take over.
- `sfx/`: the sound-effect palette.
- `THIRD_PARTY.md`: what was borrowed, from where, under which licence.

Raw footage and finished videos never go in this repo. They live in Google Drive.
