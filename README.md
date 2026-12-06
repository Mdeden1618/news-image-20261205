# The World Today — 5 December 2026

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![Rank](https://make.fun/badge/news-image-20261205/Mdeden1618/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![Reward](https://make.fun/badge/news-image-20261205/Mdeden1618/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

One image summing up the world's news of Saturday, 5 December 2026.

40 stories: 13 illustrated main stories + 27 more. Every story carries a
source and a confidence label (OFFICIAL / CONFIRMED / REPORTED / CLAIM),
plus a negative date-check audit, a "Saturday in UTC" timeline, a "Day in
Numbers" panel, and a world map with the 13 main stories pinned.

Built for make.fun's [Sum up 5 December's world news in one image](https://make.fun/bounty/news-image-20261205) bounty.

## Verification notes (build time, Sat 5 Dec ~00:45 UTC)

Three items flagged by the research phase were independently re-checked
before the build, and the fresh-news sweep (Al Jazeera, AP, Reuters, BBC)
was run for stories published after the research closed at 00:30 UTC:

- **#29 replaced:** the asteroid 2026 WZ4 flyby peaked at 23:17 UTC on
  4 Dec (only 5 Dec in CET/AEDT), so it was swapped for asteroid 2026 WN4,
  whose closest approach is Saturday 5 Dec 07:56 UTC — 2.56 million km,
  6.7 Moon distances (NASA JPL).
- **#34 verified:** the Perth Christmas Pageant is confirmed for Saturday
  5 Dec 2026, 19:00–21:00 on St Georges Terrace (City of Perth).
- **#36 verified and upgraded:** the FCS playoffs second round is eight
  games on Saturday 5 Dec, noon–10pm ET (NCAA.com).
- **Sweep rejections (all 4 Dec, correctly kept out):** the Lebanon grenade
  attack (happened Thu 3 Dec night, confirmed Fri 4 Dec), the Tunisia
  migrant boat sinking (Fri 4 Dec), the Kuno cheetah cubs (born and
  announced Fri 4 Dec), the RBI rate hike (Fri 4 Dec), the Kyiv shopping
  centre strike (Fri 4 Dec) and the Havana leaflet jet (Fri 4 Dec). No
  new verifiable 5 Dec hard-news story was found in the sweep window.

Results still pending at build time (all scheduled later on 5 Dec): the
Hasan execution (19:00 UTC), the SpaceX NROL-132 launch (19:48 UTC), F1
qualifying (14:00 UTC), the WBBL final (08:20 UTC), the UFC Riyadh main
card (18:00 UTC) and the six college football title games. They are shown
as scheduled, not as results.

## Run

`main.py` copies the bundled `image.png` to `entry.png` (1024×1024) using only the Python standard library, deterministically, no network:

    python3 main.py

Set `MAKEFUN_OUTPUT_DIR` to choose the output folder (default `/output`).
