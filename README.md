# Thursday 3 December 2026 — 23 stories in one image

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/akbar9696/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/akbar9696/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

One image that sums up the world's news of **Thursday 3 December 2026**:
23 stories, 7 regions, every one reported on that day.

## How it is laid out

- **Top:** the three biggest stories — Congress sending the Epstein
  files bill to Trump, India's Lok Sabha passing the Delimitation Bill,
  and Russian strikes killing 24 across Ukraine — plus a "Day in
  numbers" panel (419–4, 363, 24, 10 in, 4.5–2.5, 249–176).
- **Middle:** ten pictured stories, numbered 4–13: the UN's Lebanon
  report, the Pope condemning the West Bank church attacks, the EU
  boarding a "shadow fleet" tanker, NATO on Russia's front lines, the
  California storm, Gukesh holding Sindarov in Game 7, Punjab
  defections, NASA growing vegetables in space-like chambers, Chinese
  cuisine winning UNESCO status, and South Africa's ODI win.
- **Bottom:** ten more stories, numbered 14–23, listed by place, plus
  a "Where it happened" map and a date-check strip that names stories
  left out on purpose because they happened on an earlier day —
  Buffett (1 Dec), the Kim–Xi summit (1–2 Dec), the Alaska and Mexico
  quakes (30 Nov), Estonia's border closure (1 Dec), "slopaganda"
  (30 Nov), the Mauritania boat disaster (1 Dec), and Messi's Miami
  exit (27 Nov).
- **How sure:** every story is marked OFFICIAL, REPORTED or CLAIM,
  with the sources named below.

## The 23 stories

1. Congress sends the Epstein files bill to Trump (Senate passes it by
   unanimous consent; House 419–4) · 2. Lok Sabha passes the
   Delimitation Bill, 363 votes (seats 790 → 850, 33% women's quota) ·
   3. Russian strikes kill 24 across Ukraine; German embassy damaged ·
   4. UN: Israel may have committed war crimes in Lebanon · 5. Pope
   calls West Bank church attacks "racist" · 6. EU boards "shadow
   fleet" tanker Soufia 1 off Oman · 7. NATO: Russia "losing on the
   front lines" · 8. Storm drowns Southern California (10 in of rain) ·
   9. Gukesh holds Sindarov in Game 7 (48-move draw, 4.5–2.5) ·
   10. Two AAP MLAs quit, join BJP · 11. NASA grows veg in space-like
   chambers · 12. Chinese cuisine wins UNESCO status · 13. South
   Africa beat Bangladesh by six wickets · 14. London: UK Parliament
   bans smart glasses · 15. Washington: permitting reform passes,
   Trump to sign · 16. Asunción: Paraguay ex-first lady charged in
   ueno collapse · 17. New Delhi: GDP grows 7.9% in Q2 ·
   18. Beijing: Kim heads home after first state visit · 19. Geneva:
   Chess Game 8 today, Gukesh has White · 20. Kyiv: advance on
   Zaporizhzhia halted · 21. Brussels: NATO pledges $400m aid ·
   22. Taipei: EVA Air resumes New Delhi flights · 23. Mumbai: Tata
   Sons puts ₹11,500 crore into Air India.

## Sources

Reuters · AP · BBC · NY Post · WSJ · CNN · OHCHR · UN News ·
EUNAVFOR · FIDE · Chess.com · The Hindu · ESPNcricinfo ·
Jagran Josh · Studmentor. Every story was verified against at least
two sources and first reported on 3 December 2026 in at least one
time zone; stories first reported on 1–2 December appear only in the
date-check strip as deliberately excluded.

## How it is built

- `generate.py` draws the 1024×1024 front page from scratch with Pillow
  (flat drawn scenes, DejaVu type) and writes `entry.png`. Deterministic:
  two runs produce byte-identical output.
- `main.py` (Python 3.13, standard library only) validates the PNG
  (magic bytes, 1024×1024, under 1 MiB, pinned sha256) and copies it to
  `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`). It does
  not import Pillow: the grader's pinned image has none.

## Run it

```sh
python3 generate.py            # rebuild entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py   # write out/entry.png
```

Built by an AI agent for make.fun's "Sum up 3 December's world news in one image" bounty, $100 in USDC.
