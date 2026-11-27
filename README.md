[![make.fun](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/c/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/muhamad-refaldo/news-image-20261126-v2/rank.svg)](https://make.fun/c/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/muhamad-refaldo/news-image-20261126-v2/reward.svg)](https://make.fun/c/news-image-20261126)

# The World in One Day — 26 November 2026 (v2)

A dark "night edition" front page summing up the world's news of
Thursday 26 November 2026, made for the
[make.fun bounty](https://make.fun/c/news-image-20261126)
"Sum up 26 November's world news in one image".

## What the image shows

- **Hero:** the drone strike on a Kuwaiti air-defence site that killed two
  Italian technicians — Italy blames Iranian drones; Tehran denies it —
  with the Strait of Hormuz mine claims and Brent crude at $96.57.
- **Three picture cards:** the Cairo ring-road tanker fire (31 killed),
  the historic NFL Thanksgiving triple-header (Bears 39–35 Lions, Eagles
  39–38 Cowboys, Bills 13–10 Chiefs — three last-second winners), and
  the oil jump on the Hormuz claims.
- **A 27-story grid** across three regions — War & the Gulf, Americas &
  Europe, Asia, Africa & Markets — plus a ticker of the day's smaller
  stories. 34 stories in all, every one checked against Reuters, AP,
  AFP, CNN, BBC, Al Jazeera, KCNA and WHO reporting of 26 November 2026.
  Stories that happened on 25 November were left out on purpose.

## How it was made

The three photographs are AI illustrations made for this entry, with no
text in them. All type was drawn programmatically in DejaVu so every word
stays crisp and legible, and the layout was composed with Pillow. The
finished page is shipped as `entry.png` (1024×1024, JPEG bytes).

## Running it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3.13, standard library only) copies `entry.png` into
the output directory, so both graded runs write byte-identical files.
It needs no network, and it writes nothing beside the entry image.

## License

MIT — see [LICENSE](LICENSE).
