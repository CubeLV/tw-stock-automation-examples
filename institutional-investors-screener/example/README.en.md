# TPEx stocks investment trusts keep buying while foreign investors buy too (a minimal version you can run)

[繁體中文](README.md) ｜ English

After each trading day's close, this finds **stocks listed on the Taipei Exchange (TPEx)** that investment trusts (Taiwan's domestic fund managers) have net bought for three or more days in a row, that foreign investors also net bought that day, and that average 1,000 lots (1 lot = 1,000 shares) or more a day, and writes a Markdown report. It uses only the Python standard library, and GitHub Actions runs it at 18:30 Taipei time on every trading day.

- Latest report: [`reports/latest.md`](reports/latest.md) (one per day; older ones are in [`reports/`](reports/))
- Program: [`screen.py`](screen.py)
- Schedule: [`.github/workflows/institutional-screener.yml`](../../.github/workflows/institutional-screener.yml)

This is the minimal code version of the [institutional flow screen](../README.en.md) use case: it only screens and writes the report. If you want it without writing code, running every day by itself, and stopping to ask you when a decision is needed (whether to add a stock to your watchlist), send this sentence to [CubeLV](https://cubelv.com/en/use-cases/institutional-investors-screener/):

```text
Every day after the close, find stocks that investment trusts have net bought three days in a row and that foreign investors are also buying. Leave out thinly traded ones, and ask me before adding any to my watchlist.
```

## Rules

| Rule | Default | Option |
|---|---|---|
| Trading days in a row with investment trust net buying | 3 or more (looks back up to 10 trading days) | `--min-streak` |
| Foreign investors net buying that day | more than 0 | — |
| Average daily volume | 1,000 lots or more over the last 20 trading days | `--min-avg-lots` |
| Scope | TPEx stocks with four-digit codes | — |

Results are sorted by foreign net buying.

## Run it yourself

```bash
python3 screen.py
python3 screen.py --min-streak 5 --min-avg-lots 2000
```

Requires Python 3.9 or later; nothing to install. Reports go to `reports/<date>.md` and `reports/latest.md`, and the day's volume is saved to `data/volume/<date>.csv`.

To run it on your own GitHub account: fork this repo, enable workflows on the Actions tab and press "Run workflow". After that it runs every trading day.

## Data sources and license

| Data | Dataset on Taiwan's government open data platform | Provider | License |
|---|---|---|---|
| TPEx stocks: daily trading by the three major institutional investor groups | [data.gov.tw/dataset/11856](https://data.gov.tw/dataset/11856) | Securities and Futures Bureau, Financial Supervisory Commission (data produced by the Taipei Exchange) | Open Government Data License, version 1.0 |
| TPEx stock quotes | [data.gov.tw/dataset/11370](https://data.gov.tw/dataset/11370) | Securities and Futures Bureau, Financial Supervisory Commission (data produced by the Taipei Exchange) | Open Government Data License, version 1.0 |

Data source: Taipei Exchange, via Taiwan's government open data platform, provided under the [Open Government Data License, version 1.0](https://data.gov.tw/license).

- The program reads the download URLs listed on those two dataset pages. For institutional trading it adds a `d=<ROC year>/<month>/<day>` parameter to the same URL to get earlier trading days and count buying streaks.
- The quotes dataset only has the latest day, so the program saves that day's volume in `data/volume/` (keeping the last 20 trading days) and averages over the days saved; during the first days the report says how many days were used.
- TPEx stocks only: institutional trading data for TWSE-listed stocks is not on the government open data platform.

## Limits

- Institutional trading is published only after each close, so the screen uses after-close data, not intraday data.
- The institutional data lists only stocks that institutions traded that day; a day with no investment trust trading ends the streak.
- GitHub Actions schedules can run minutes to an hour late; on public holidays there is no new data and the report stays on the latest trading day.

## Disclaimer

This is a tool and automation, not investment advice, and it does not place orders. Stocks in the report are not recommendations. Whether to buy or sell, and what, is your own decision and your own risk.

The code is released under the MIT License; see [LICENSE](../../LICENSE).
