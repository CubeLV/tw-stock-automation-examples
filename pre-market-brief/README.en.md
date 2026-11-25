# Taiwan pre-market brief: Today's key points, ready before the open

[繁體中文](README.md) ｜ English

Describe it in one sentence and CubeLV builds a morning brief app: at 8 am every trading day it puts the US close, the TAIEX futures night session and news on your holdings on one page and sends it to you. It asks on a handoff card before researching any holding with major news. With the actual blueprint, drafts and handoff card.

What you need to read before the open is scattered across several places. CubeLV builds a brief that puts itself together at 8 am every trading day: last night's US market, the TAIEX futures night session and news on your holdings on one page. When a holding has major news, it asks whether to research it in depth.

> Text and screenshots on this page are copied from the CubeLV use case page https://cubelv.com/en/use-cases/pre-market-brief/ .

## The sentence sent to CubeLV

```text
At 8 am every trading day, put the US close, the TAIEX futures night session and news on my holdings on one page and send it to me. If a holding has major news, ask me before researching it in depth.
```

### The CEO asked these first

Where there was a recommended option, we picked it. Where there was none, we left it to the CEO. You can also type your own answer.

1. Which market should this morning brief focus on?
   - Left to the CEO: (it recommended focusing on Taiwan stocks and covering the US market only where it affects them)

## The blueprint it built

The blueprint is the structure of the whole app: which agent does each step, where the data is kept and which step stops to wait for you. Once the app is built, this is your map of it.

The screenshots are real captures of CubeLV in its Traditional Chinese interface; the names and descriptions on this page are translations.

CubeLV named this app “Daily morning investing brief”: 2 agents, 1 plugin, 2 data sets, 1 kind of handoff card.

![The blueprint CubeLV drew for “Daily morning investing brief”: two agents (Brief Writer and Holdings News Researcher), a Pre-market Overview plugin and a Deep Research Check handoff card](images/blueprint.webp)

| Kind | Name | What it does |
|---|---|---|
| Data source | Market data | The US close, the TAIEX futures night session and quotes and news for your holdings. |
| Agent | Brief Writer | At 8 am every trading day, turns last night's US market, the TAIEX futures night session and news on your holdings into a brief and sends you a summary by push notification. Holdings with major news are passed on. |
| Agent | Holdings News Researcher | Researches the holding you approve in depth and writes a stock research report. |
| Plugin | Pre-market Overview | Opens straight to last night's US market, the TAIEX futures night session and your holdings; tap a holding for its quote, candlestick chart and major news. |
| Data | Daily Morning Brief | One a day, all kept for later. |
| Data | Stock Research Reports | The results of in-depth research. |
| Handoff card | Deep Research Check | When a holding has major news, stops to ask whether it is worth the time to research in depth. |

## Handoff card: where it stops to ask you

**Deep Research Check**

- When it appears: While the Brief Writer puts the brief together, holdings with major news are listed on one card under “To review”. This was the first run after building, and it caught a major news item on MPI (6223) from the watchlist.
- What the card shows:
  - How many holdings have major news
  - Why each one is worth researching, with the date and a link to the source
- What you can press:
  - **Research in depth (one button per stock)**: the Holdings News Researcher writes a full report
  - **None**: just good to know

![The actual handoff card: 1 holding has major news, with a Research in depth button for each stock and None at the bottom](images/card.webp)

## Screen drafts

Drafts show what the screens will look like. The stocks and numbers in them only fill out the layout and are not recommendations. To change something, point at the draft and say it. Nothing is built until you press “Start building”.

### Pre-market Overview

![Draft of the Pre-market Overview plugin: last night's US market, the TAIEX futures night session and your holdings, plus one holding's quote and major news](images/draft-1.webp)

The first screen opens to last night's Dow, Nasdaq and Philadelphia Semiconductor Index, the TAIEX futures night session and whether each holding has major news today. At the bottom it reminds you how many stocks are waiting for you to decide on in-depth research. The second screen opens one holding with its close, change, your profit or loss on it, a candlestick chart and the sources of the major news.

## Doing it by hand vs. with CubeLV

| | By hand | With CubeLV |
|---|---|---|
| US market and night session | Open several apps or sites to check the Dow, Nasdaq, Philadelphia Semiconductor Index and the TAIEX futures night session. | The Brief Writer puts it all on one page at 8 am every trading day and sends you a summary. |
| Holdings news | Search the news one stock at a time, and often miss things. | Only news on your holdings, with times and sources. |
| Major news | You only think about researching once you see it, and the research has nowhere to live afterward. | A holding with major news gets a handoff card. Research starts only when you press Research in depth, and the report is saved in Stock Research Reports. |
| Looking back | Once you've read it, it's gone. | Every brief is saved in Daily Morning Brief, and Pre-market Overview opens any time. |

## What it does not do

- It does not place orders or tell you what to buy or sell today.
- You tell it your holdings: type the tickers and number of lots (1 lot = 1,000 shares), or drop in a screenshot of your broker's holdings page.
- News comes from public sources. The brief is a summary and is not guaranteed to be complete or real-time.

## Source and license

- Use case page: https://cubelv.com/en/use-cases/pre-market-brief/
- Traditional Chinese version: https://cubelv.com/use-cases/pre-market-brief/
- Screenshots: from the cubelv.com use case page; original image URLs: <https://cubelv.com/use-cases/pre-market-brief/blueprint.webp>, <https://cubelv.com/use-cases/pre-market-brief/card.webp>, <https://cubelv.com/use-cases/pre-market-brief/draft-1.webp>
- The questions, blueprint, drafts and handoff card on this page are what CubeLV actually showed on November 18, 2026, when we sent it the original Traditional Chinese version of the sentence above from a test account.
- Text and screenshots on this page are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); credit "CubeLV (cubelv.com)". See the [root README](../README.en.md#license).

CubeLV provides tools and automation, not investment advice, and it does not place orders for you. Stocks and numbers on these screens are examples only, not recommendations. Whether to buy or sell, and what, is your own decision and your own risk.

[Back to all use cases](../README.en.md)
