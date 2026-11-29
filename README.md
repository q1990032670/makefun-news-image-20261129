# The Daily World Record — 29 November 2026 in one image

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/q1990032670/makefun-news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/q1990032670/makefun-news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

An original newspaper-front-page-style image summing up the world news
of **Sunday 29 November 2026**, built for the make.fun competition
`news-image-20261129`. The invented masthead is *The Daily World Record*;
no real newspaper branding is used.

## Stories pictured

- **Lead — Myanmar:** three days of military airstrikes kill about 60;
  a bomb hits a wedding venue in Moe Bye (21 dead, five of them children,
  40+ wounded), a school and monastery in Magway (29 dead) and a market
  in Mrauk-U (9 dead).
- **Spain votes today:** snap general election, 38.6 million eligible,
  all 350 Congress seats; polls put the PP on ~32%, the PSOE on ~29% and
  Vox on ~17%, with the PP and Vox together projected on ~190 seats.
- **Afghanistan:** an explosion at a school outside Asadabad, Kunar,
  kills 10 and wounds 110, most of them children; a mining explosives
  depot is blamed.
- **Ukraine:** Russian drone attacks kill at least 10 civilians, seven
  in Nizhyn; Russia claims it downed 1,246 Ukrainian drones overnight.
- **Black Friday:** US online sales hit a record $13.1 billion, up
  11.1%; a magnitude 5.0 quake off Manhattan Beach shakes Los Angeles.
- **Briefs:** Iran says the Strait of Hormuz stays shut; a Gaza envoy
  survives a strike; Costa Rica bars a UN envoy; a ship sinks off Cuba;
  Taiwan's ruling party gains in local elections.

Every fact comes from the day's reporting (Reuters, AP, AFP, Al Jazeera,
Adobe Analytics).

## Files

- `entry.png` — the 1024×1024 JPEG front page (328,834 bytes)
- `main.ts` — the entry program (Node 22, stdlib only)
- `draw.py` — the script that drew the image (kept for reference; not
  part of the graded program)

## Run

```sh
mkdir -p /tmp/out && MAKEFUN_OUTPUT_DIR=/tmp/out node main.ts
```

`main.ts` copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`
(default `/output`) and verifies the sizes match. It is deterministic:
two runs write byte-identical files.

## License

MIT — see `LICENSE`.
