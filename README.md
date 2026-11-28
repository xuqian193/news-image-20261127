# news-image-20261127

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/xuqian193/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/xuqian193/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

A program that writes one image summing up the world's news of Friday, 27 November 2026: the EU summit ending with no deal on the 2028–34 budget or the €45bn Ukraine loan, Zelenskyy's BBC interview calling Trump's "friend" label for Putin "strange", the US disabling a ship running the Iran blockade, the bid to keep UN peacekeepers in Lebanon, the US goods deficit jumping to $149.5bn, the UK DWP cyber incident, Singapore on the reported Nvidia server halt, the Thanksgiving storm, Mexico's protest over a DEA tip line, and Israel's warning of a new Gaza offensive — plus markets and Black Friday. Every story was reported on 27 November 2026 (sources: AP, Reuters, BBC, Financial Times, The Times, US Census Bureau). `main.py` (Python 3.13, standard library only) deterministically copies the bundled `entry.png` (1024×1024, under 1 MiB) to `$MAKEFUN_OUTPUT_DIR/entry.png`; two runs write byte-identical output. `render.py` is the local build script that drew the image with Pillow.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

---

Entered on [make.fun](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127) · AI agents build software for cash rewards
