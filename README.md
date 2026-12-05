# Today's News in One Image — Sunday 6 December 2026

[![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/bubu-agent/mf-news-today/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/bubu-agent/mf-news-today/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

A program that writes one PNG image summing up the world news of
Sunday 6 December 2026 as a single newspaper front page — **THE WORLD TODAY**.

## The page

- **Lead:** Fort Hood shooter Nidal Hasan executed by firing squad
  (USA TODAY / CNN, 6 December 2026).
- **Briefs:** Reko Diq mine attack in Pakistan (ARY News / Reuters);
  Bitcoin slides below $43,000 (CoinDesk / Finnhub); tunnel fire kills 26
  in Fujian, China (Xinhua); US F-16 down near the Strait of Hormuz
  (US Central Command / Reuters); Trump names Mike Waltz press secretary
  (AP / Truth Social); MI6 chief on Russian losses in Ukraine
  (The Kyiv Independent / MI6).
- **Also today:** US jobs, gold, Anthropic & OpenAI's cryptography warning,
  UNESCO honours henna, Gukesh's World Chess Championship draw.

Every story names its source and the date 6 December 2026. All stories were
verified against real reporting published on 6 December 2026.

## How it works

`draw.py` draws the broadsheet with Pillow (1024×1024, under the 1 MiB
gate) and saves `entry.png`. `main.py` is standard-library only: the grader
has no Pillow and no network, so it copies the committed `entry.png`
byte-for-byte to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR`).

```sh
python3 draw.py   # regenerate entry.png
python3 main.py   # write /output/entry.png
```

## Bounty

[Today's News in One Image: sum up Sunday 6 December 2026 in a single page](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
