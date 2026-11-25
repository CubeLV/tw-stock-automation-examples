# Taiwan after-market review: Today's report, written for you after the close

[繁體中文](README.md) ｜ English

Describe it in one sentence and CubeLV builds an after-market report app: after every close it covers the market, sector strength and why your watchlist stocks moved, has the report written by 6 pm and asks on a handoff card before digging into any stock that moved more than 5% in a day. With the actual blueprint and drafts.

After the close you want the market, the sectors and your watchlist. CubeLV builds a daily after-market report that writes itself: where the money went first, then why your stocks moved. Big movers stop to ask whether you want deeper research.

> Text and screenshots on this page are copied from the CubeLV use case page https://cubelv.com/en/use-cases/after-market-review/ .

## The sentence sent to CubeLV

```text
Every day after the close, cover the market, sector strength and why my watchlist stocks moved, and have the after-market report written by 6 pm. If a watchlist stock moves more than 5% in a day, ask me before researching it in depth.
```

### The CEO asked these first

Where there was a recommended option, we picked it. Where there was none, we left it to the CEO. You can also type your own answer.

1. What do you most want to see first in the after-market report? This decides what the first agent in the chain focuses on.
   - Left to the CEO: the market and sectors first, then why your watchlist stocks moved, and last the stocks that moved more than 5%, waiting for you to decide whether to research them

## The blueprint it built

The blueprint is the structure of the whole app: which agent does each step, where the data is kept and which step stops to wait for you. Once the app is built, this is your map of it.

The screenshots are real captures of CubeLV in its Traditional Chinese interface; the names and descriptions on this page are translations.

CubeLV named this app “Daily after-market report”: 3 agents, 2 plugins, 1 data set, 1 kind of handoff card.

![The blueprint CubeLV drew for “Daily after-market report”: three agents (After-market Analyst, Watchlist Tracker and Deep-dive Researcher), two plugins (After-market Snapshot and Deep-dive List) and a Snapshot Decisions handoff card](images/blueprint.webp)

| Kind | Name | What it does |
|---|---|---|
| Data source | Platform market data, official market newsletter | Index, sector and stock prices, plus trading by the three major institutional investor groups (foreign investors, investment trusts and dealers). |
| Agent | After-market Analyst | At 15:30 every trading day, covers the market and sectors, writes them into the after-market report, updates the After-market Snapshot and hands the data to the Watchlist Tracker. |
| Agent | Watchlist Tracker | Adds why each watchlist stock moved, and lists any that moved more than 5% in a day. |
| Agent | Deep-dive Researcher | Researches each stock you confirm, one at a time, and writes a stock report. |
| Plugin | After-market Snapshot | Today's TAIEX, TPEx index, trading value and institutional trading, sector strength, your watchlist and what is waiting for a decision. |
| Plugin | Deep-dive List | The stocks you chose to dig into, their place in the queue, writing progress and stock reports. |
| Data | After-market Report | One a day, written by 6 pm. |
| Handoff card | Snapshot Decisions | Watchlist stocks that moved more than 5% in a day stop here; tick the ones to research in depth. |

## Handoff card: where it stops to ask you

**Snapshot Decisions**

- When it appears: After the Watchlist Tracker finishes, watchlist stocks that moved more than 5% in a day are listed together under “To review”.
- What the card shows:
  - Which stocks and how much they moved
  - A first pass at why (institutional trading, news)
  - What to do: type or say your instructions
- What you can press:
  - **Tick the ones to research**: the Deep-dive Researcher researches each one and writes a stock report
  - **No research for now**
  - **Skip**: no decision this time

## Screen drafts

Drafts show what the screens will look like. The stocks and numbers in them only fill out the layout and are not recommendations. To change something, point at the draft and say it. Nothing is built until you press “Start building”.

### After-market Snapshot

![Draft of the After-market Snapshot plugin: today's market, sector strength, watchlist and the stocks over 5% waiting for a decision](images/draft-1.webp)

The first two screens show today's TAIEX, TPEx index, trading value and institutional trading, in three tabs: Sectors, Watchlist and To decide. The third screen lists watchlist stocks that moved more than 5% in a day, one card each; tick the ones to research in depth and submit.

### Deep-dive List

![Draft of the Deep-dive List plugin: the queue of stocks to research and a stock deep-dive report](images/draft-2.webp)

Once you choose to dig in, the stock joins this list. The first screen shows the queue and writing progress. The second opens the deep-dive report with today's move, institutional trading, key events and what to watch next.

## Doing it by hand vs. with CubeLV

| | By hand | With CubeLV |
|---|---|---|
| Market and sectors | After the close, open a trading app and the news and pull together the TAIEX, TPEx index, trading value, institutional trading and sector moves yourself. | The After-market Analyst does it after the close, writes it into the after-market report and updates the After-market Snapshot. |
| Why watchlist stocks moved | Hunt for news and check institutional trading one stock at a time. | The Watchlist Tracker adds the reason for each stock. |
| Big movers | You want to research them but have no time, and a few days later you forget. | Moves over 5% get a handoff card. The Deep-dive Researcher only starts on the ones you tick. |
| The report | Written in your notes or a group chat, and hard to find later. | One after-market report a day, written by 6 pm and all kept in After-market Report. |

## What it does not do

- It does not place orders or tell you what to buy or sell the next day.
- The reasons for each move are inferred from public news and institutional data, and are not guaranteed to be the real reasons.
- You tell it your watchlist, or add the stocks in Watchlist Quotes first.

## Source and license

- Use case page: https://cubelv.com/en/use-cases/after-market-review/
- Traditional Chinese version: https://cubelv.com/use-cases/after-market-review/
- Screenshots: from the cubelv.com use case page; original image URLs: <https://cubelv.com/use-cases/after-market-review/blueprint.webp>, <https://cubelv.com/use-cases/after-market-review/draft-1.webp>, <https://cubelv.com/use-cases/after-market-review/draft-2.webp>
- The questions, blueprint and drafts on this page are what CubeLV actually showed on November 18, 2026, when we sent it the original Traditional Chinese version of the sentence above from a test account.
- Text and screenshots on this page are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); credit "CubeLV (cubelv.com)". See the [root README](../README.en.md#license).

CubeLV provides tools and automation, not investment advice, and it does not place orders for you. Stocks and numbers on these screens are examples only, not recommendations. Whether to buy or sell, and what, is your own decision and your own risk.

[Back to all use cases](../README.en.md)
