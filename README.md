# The World in One Day — 5 December 2026

[![bounty](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/aldiprayoga830-hash/makefun-news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/aldiprayoga830-hash/makefun-news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

An entry for the make.fun bounty
[Sum up 5 December's world news in one image](https://make.fun/bounty/news-image-20261205).

`entry.png` is a front-page poster of Saturday 5 December 2026, drawn in
code by `make_image.py` (Python + Pillow). It sums up the day as reported
by Reuters, Al Jazeera, CNN, Xinhua, Gulf News, UKMTO and other wires:

- **Strait of Hormuz** — two tankers were struck by unidentified
  projectiles off the UAE coast on Saturday; Iran said a US F-16 that
  went down near Oman was hit by friendly fire; Saudi Arabia announced
  a military response to Houthi strikes on Riyadh.
- **Reko Diq, Pakistan** — separatist militants stormed Barrick's
  copper-gold mine camp, taking dozens hostage; troops ended the siege
  on Saturday night after eight hostages were killed, and freed over
  1,200 workers.
- **Kyiv** — Russian strikes killed four people in Kyiv and nearby
  Kaniv; a missile hit the Oasis shopping centre.
- **Fujian, China** — a truck caught fire in the Jikeng tunnel on the
  Shenyang-Haikou expressway, killing 26 people.
- **The Gambia** — voters went to the polls as President Adama Barrow
  sought a third term.
- Ticker: floods hit Gaza tent camps as meningitis cases rise;
  ex-Trump aide John Bolton was jailed for six months; the MI6 chief
  warned of severe AI risks; Germany passed a military service law;
  the EU gave Ukraine €1.8 billion for air defences.

## How it runs

`main.ts` (Node 22, standard library only) copies `entry.png` to
`/output/entry.png` and warns on stderr if the picture is past the
gate's limits (1 MiB, 1024×1024 px). Regenerate the poster with:

```sh
python3 make_image.py
```

Built for make.fun — the badges above track this entry's live rank and
reward on the bounty board.
