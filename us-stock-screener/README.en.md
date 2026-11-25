# US stock screening: Screen on your own rules before the US open

[繁體中文](README.md) ｜ English

Describe it in one sentence and CubeLV builds a US stock screening app: before every US open it screens all US stocks on your rules (for example, a market cap of US$10 billion or more and ten straight years of dividends), researches new entries first and asks on a handoff card before adding any to your watchlist. With the actual blueprint and drafts.

Rules for US stocks fit in one sentence too. CubeLV builds an app that runs by itself before the US open: it screens once a day and compares with the day before to find new entries. They are researched first and go on your watchlist only when you say yes.

> Text and screenshots on this page are copied from the CubeLV use case page https://cubelv.com/en/use-cases/us-stock-screener/ .

## The sentence sent to CubeLV

```text
Every day before the US open, screen US stocks on my rules: a market cap of US$10 billion or more and dividends paid ten years in a row. Research the new ones first, and ask me before adding any to my watchlist.
```

### The CEO asked these first

Where there was a recommended option, we picked it. Where there was none, we left it to the CEO. You can also type your own answer.

1. The CEO first ran the rules once (US close on November 17, 355 stocks matched), then asked whether to make it a system that runs every day
   - Typed: use my market cap and dividend years, and decide the rest yourself

## The blueprint it built

The blueprint is the structure of the whole app: which agent does each step, where the data is kept and which step stops to wait for you. Once the app is built, this is your map of it.

The screenshots are real captures of CubeLV in its Traditional Chinese interface; the names and descriptions on this page are translations.

CubeLV named this app “US high-dividend screen”: 2 agents, 1 plugin, 1 data set, 1 kind of handoff card.

![The blueprint CubeLV drew for “US high-dividend screen”: two agents (Pre-open Screener and New Entry Researcher), a US High-Dividend Screen plugin and an Add to Watchlist handoff card](images/blueprint.webp)

| Kind | Name | What it does |
|---|---|---|
| Data source | US stock screening snapshot | Market cap, years of consecutive dividends and other fields for all US stocks, updated daily. |
| Data source | US options and quotes, financial news | Quotes and news used in research. |
| Agent | Pre-open Screener | At 21:30 Taipei time every day (before the US open), screens on your rules, compares with the day before to find new entries and writes them into today's list. |
| Agent | New Entry Researcher | Researches each new entry one at a time, looking at financials, valuation, dividend history and recent news, then writes a research note and gives a conclusion. |
| Plugin | US High-Dividend Screen | Each day's list and new entries; tap a stock for the research conclusion. |
| Data | US Screening Log | Each day's list and research notes. |
| Handoff card | Add to Watchlist | Each researched stock stops to ask you; it is added to your watchlist only when you agree. |

## Handoff card: where it stops to ask you

**Add to Watchlist**

- When it appears: Each time the New Entry Researcher finishes a stock, it opens a card under “To review”.
- What the card shows:
  - Which stock, its market cap, dividend yield and years of consecutive dividends
  - The research conclusion (open the research note to see the evidence)
  - What to do: type or say your instructions
- What you can press:
  - **Add to watchlist**: it goes on your watchlist
  - **No**: stop following this one for now
  - **Skip**: no decision this time

## Screen drafts

Drafts show what the screens will look like. The stocks and numbers in them only fill out the layout and are not recommendations. To change something, point at the draft and say it. Nothing is built until you press “Start building”.

### US High-Dividend Screen

![Draft of the US High-Dividend Screen plugin: each day's list and new entries, plus one stock's research conclusion](images/draft-1.webp)

The first screen is the daily list. The top shows the rules, how many stocks match and how many are new today; new entries come first, and each one has “Research” and “Skip” buttons. The second screen opens one stock with its research conclusion, dividend yield, P/E and years of consecutive dividends, with “Add to watchlist” and “No” at the bottom.

## Doing it by hand vs. with CubeLV

| | By hand | With CubeLV |
|---|---|---|
| Screening | Set your rules on a US stock screening site and export a list. | The Pre-open Screener screens on your rules before every US open. |
| Finding new entries | Compare today's list with yesterday's yourself. | It compares with the day before automatically, and new entries come first. |
| Research | Go through financials, dividend history and news one stock at a time. | The New Entry Researcher writes the research note and conclusion first. |
| Deciding to follow | After reading, you forget why you wanted to follow it. | One handoff card per stock; it is added only when you agree, and the research note is kept. |

## What it does not do

- It does not place orders or say which stock is worth buying.
- Screening uses the platform's daily US stock screening snapshot, which does not update during the session.
- “New entries” are found by comparing with the previous day, so on the first day there is nothing to compare against.

## Source and license

- Use case page: https://cubelv.com/en/use-cases/us-stock-screener/
- Traditional Chinese version: https://cubelv.com/use-cases/us-stock-screener/
- Screenshots: from the cubelv.com use case page; original image URLs: <https://cubelv.com/use-cases/us-stock-screener/blueprint.webp>, <https://cubelv.com/use-cases/us-stock-screener/draft-1.webp>
- The questions, blueprint and drafts on this page are what CubeLV actually showed on November 18, 2026, when we sent it the original Traditional Chinese version of the sentence above from a test account.
- Text and screenshots on this page are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); credit "CubeLV (cubelv.com)". See the [root README](../README.en.md#license).

CubeLV provides tools and automation, not investment advice, and it does not place orders for you. Stocks and numbers on these screens are examples only, not recommendations. Whether to buy or sell, and what, is your own decision and your own risk.

[Back to all use cases](../README.en.md)
