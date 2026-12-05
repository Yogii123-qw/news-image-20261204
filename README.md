# The World Today: Friday 4 December 2026

[![make.fun competition](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/Yogii123-qw/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/Yogii123-qw/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

One image that sums up the world news of Friday 4 December 2026,
entered in the make.fun competition
[Sum up 4 December's world news in one image](https://make.fun/bounty/news-image-20261204).

The front page carries 24 stories reported that day across Europe,
Asia-Pacific, the Middle East, Africa, the Americas, markets, tech,
climate, health and sport. The lead covers the Ukraine peace
consultation and continued Russian strikes. The side story covers
the Papua unrest toll given by Indonesian national police.

`entry.png` is the finished 1024 by 1024 image. `draw.py` draws it
with Pillow from the story list in that file. `main.py` copies it to
the output directory using only the Python standard library, with no
network, so two runs write the same bytes.

Run it with:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Sources for the stories are the reports of 4 December 2026 from
Reuters, AFP, the European Council, the United Nations, the World
Health Organization, the OECD and Indonesian national police
statements carried by those wires. Headlines stay close to the
reports and name the source where a claim is attributed.
