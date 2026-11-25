# Taiwan stock daily automation examples

[繁體中文](README.md) ｜ English

Is there a tool that does Taiwan stock market chores automatically every day: a pre-market brief, an after-market report, AI stock screening, institutional flow screening, active ETF holdings comparison, price alerts or dividend tracking? This repo collects 10 investing workflows that run every day. Each comes with the actual sentence sent to [CubeLV](https://cubelv.com/en/use-cases/) and what it built: the blueprint (which agent does each step and when it runs) and the handoff card (which step stops to wait for your decision). The institutional flow screen also has a Python program you can run yourself: GitHub Actions screens TPEx stocks that investment trusts keep buying while foreign investors buy too after every trading day's close, and the latest report is in [`reports/latest.md`](institutional-investors-screener/example/reports/latest.md).

Tools and automation, not investment advice; no orders are placed.

## 10 use cases

| Use case | The sentence sent to CubeLV | Handoff card (where it stops to ask you) |
|---|---|---|
| [AI stock screening](ai-stock-screener/README.en.md) | Every day before the open, screen Taiwan stocks on my rules: revenue up at least 20% year over year and a P/E of 15 or below. Research the new ones first, and ask me before adding any to my watchlist. | Screen Candidate |
| [Institutional flow screen](institutional-investors-screener/README.en.md) (with [runnable code](institutional-investors-screener/example/)) | Every day after the close, find stocks that investment trusts have net bought three days in a row and that foreign investors are also buying. Leave out thinly traded ones, and ask me before adding any to my watchlist. | Dual-buy Candidate |
| [US stock screening](us-stock-screener/README.en.md) | Every day before the US open, screen US stocks on my rules: a market cap of US$10 billion or more and dividends paid ten years in a row. Research the new ones first, and ask me before adding any to my watchlist. | Add to Watchlist |
| [Taiwan pre-market brief](pre-market-brief/README.en.md) | At 8 am every trading day, put the US close, the TAIEX futures night session and news on my holdings on one page and send it to me. If a holding has major news, ask me before researching it in depth. | Deep Research Check |
| [Taiwan after-market review](after-market-review/README.en.md) | Every day after the close, cover the market, sector strength and why my watchlist stocks moved, and have the after-market report written by 6 pm. If a watchlist stock moves more than 5% in a day, ask me before researching it in depth. | Snapshot Decisions |
| [Dividend portfolio tracker](dividend-tracker/README.en.md) | I hold 10 lots each of 0056, 00878 and Mega Financial (2886). Record every dividend and remind me a week before each ex-dividend date. Once a month, work out the yield and the dividends I've received this year. If a stock's yield falls below 4%, ask me before dropping it from my dividend list. | Keep or Drop |
| [Active ETF holdings changes](active-etf-holdings/README.en.md) | Every day after the close, compare the holdings published by Taiwan's active ETFs and list the new buys, adds and exits for me. Research stocks that were added three days in a row, and ask me before adding them to my watchlist. | Add Research Decision |
| [Stock price alerts](price-alert/README.en.md) | Notify me when a watchlist stock falls to the price I set or drops more than 5% in a day, with that day's news and institutional trading. Ask me before changing an alert price. | Change the alert price? |
| [Stock backtest](stock-backtest/README.en.md) | Backtest my screening rules over the past three years and tell me the win rate, return and maximum drawdown. Rerun it whenever I change the rules, and ask me before switching to the new rules. | Rule Confirmation |
| [Trading journal](trading-journal/README.en.md) | I want a reason recorded for every trade. After each trade, ask me on a card why I bought or sold, and every Friday review the week's trades, my profit and loss and whether I followed my plan. | Trade Reason |

Each folder has:

- What the workflow does
- The actual sentence sent to CubeLV, and the questions CubeLV asked first
- The blueprint it built: which agent does each step, when it runs and where the data is kept
- The handoff card: which step stops to ask you, what the card shows and what you can press
- Screenshots of the blueprint, drafts and handoff card (from the cubelv.com use case pages)
- A link to the CubeLV use case page

The content is copied from the [cubelv.com investing use case pages](https://cubelv.com/en/use-cases/), which show what CubeLV actually produced on November 18, 2026, when the sentence was sent from a test account. The screenshots are of CubeLV's Traditional Chinese interface; stocks and numbers in them are examples only.

## An example you can run

[`institutional-investors-screener/example/`](institutional-investors-screener/example/README.en.md): screens TPEx stocks that investment trusts have net bought three or more days in a row, that foreign investors also net bought that day, and that average 1,000 lots or more a day.

- Python standard library only, nothing to install: `python3 institutional-investors-screener/example/screen.py`
- [GitHub Actions](.github/workflows/institutional-screener.yml) runs it at 18:30 Taipei time on every trading day and commits the report back to the repo
- Data source: Taipei Exchange, via Taiwan's government open data platform ([11856](https://data.gov.tw/dataset/11856), [11370](https://data.gov.tw/dataset/11370)), provided under the [Open Government Data License, version 1.0](https://data.gov.tw/license)

If you want it without writing code, running every day by itself and stopping to ask you when a decision is needed, use the CubeLV sentence.

## What CubeLV is

[CubeLV](https://cubelv.com/) turns one sentence into an app that runs every day: it asks its questions first and draws the blueprint and drafts, and nothing is built until you press "Start building". Once built, agents work on schedule and stop on a handoff card wherever a decision is yours. The 10 above are investing examples that were actually built; if your investing homework is not here, describe the job you want done every day in your own words.

## Disclaimer

Tools and automation, not investment advice; no orders are placed. CubeLV provides tools and automation, not investment advice, and it does not place orders for you. Stocks and numbers on the screens and in the reports are examples only, not recommendations. Whether to buy or sell, and what, is your own decision and your own risk.

## License

- Code (`*.py` and the GitHub Actions workflow): [MIT](LICENSE)
- Text and screenshots: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); credit "CubeLV (cubelv.com)"
- Data in `institutional-investors-screener/example/data/` and the generated reports: Taipei Exchange open data under the [Open Government Data License, version 1.0](https://data.gov.tw/license)
