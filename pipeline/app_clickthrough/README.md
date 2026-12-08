# App click-throughs (Thanksgiving v2, his note 2026-12-08)
"You couldn't screenshot and click through buttons. When I created a video on the platform, the agent was able to do that."

When he talks about one of his own apps, show the REAL app being tapped through, never a stock picture.
1. Find the app's repository with `list_repos` and clone it into the scratchpad (never into this repo).
2. Build it LOCALLY with its own made-up data (the hospital app: `scripts/screens/serve.sh`, which uses a fake database).
   Never the live or testing site, never real data.
3. Hide the client's name: build with a neutral brand (the hospital app reads `NEXT_PUBLIC_BRAND`; add a `demo` brand,
   "Demo Hospital", in your local copy only) and swap any record number prefix that spells the client's initials.
   Skip any screen that prints the client's name in fixed text (the hospital app's receipt).
4. `APP_REPO=<checkout> node record_hospital_app.cjs` records phone-size videos of real taps (a soft ring shows each tap).
5. Use each clip as a `clip` shot with `speed` 0.6 to 0.8, so the taps and scrolls are calm.
Nothing from the app's repository, and no client name, is ever committed here.
