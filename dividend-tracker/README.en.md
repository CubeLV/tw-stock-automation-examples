# Dividend portfolio tracker: Dividends, ex-dividend dates and yield, recorded for you

[繁體中文](README.md) ｜ English

Describe it in one sentence and CubeLV builds a dividend portfolio app: it logs every dividend, sends a push reminder a week before each ex-dividend date, works out yield and dividends received this year every month and asks on a handoff card whether to drop a stock when its yield falls below your threshold. With the actual blueprint, drafts and handoff card.

If you need to track dividends, ex-dividend dates and yield on a dividend portfolio, CubeLV can build you a dividend app that keeps the records itself. Tell it once which stocks you hold and how many lots (1 lot = 1,000 shares). It works out dividends, ex-dividend dates and yield, and stops to ask about any stock that falls below your threshold.

> Text and screenshots on this page are copied from the CubeLV use case page https://cubelv.com/en/use-cases/dividend-tracker/ .

## The sentence sent to CubeLV

```text
I hold 10 lots each of 0056, 00878 and Mega Financial (2886). Record every dividend and remind me a week before each ex-dividend date. Once a month, work out the yield and the dividends I've received this year. If a stock's yield falls below 4%, ask me before dropping it from my dividend list.
```

### The CEO asked these first

The sentence already says which stocks, how many lots of each and the threshold, so the CEO asked nothing. It looked up the holdings and this year's dividends, recorded them in Dividend Log and went straight to the blueprint.

## The blueprint it built

The blueprint is the structure of the whole app: which agent does each step, where the data is kept and which step stops to wait for you. Once the app is built, this is your map of it.

The screenshots are real captures of CubeLV in its Traditional Chinese interface; the names and descriptions on this page are translations.

CubeLV named this app “Automatic dividend tracking”: 3 agents, 1 plugin, 2 data sets, 1 kind of handoff card.

![The blueprint CubeLV drew for “Automatic dividend tracking”: three agents (Dividend Recorder, Ex-dividend Reminder and Monthly Yield Calculator), a Dividend Yield Dashboard plugin and a Keep or Drop handoff card](images/blueprint.webp)

| Kind | Name | What it does |
|---|---|---|
| Data source | Taiwan stock prices and dividend announcements | Closing prices, ex-dividend dates and the amount of each dividend. |
| Agent | Dividend Recorder | Records the actual amount of each dividend based on your lots, and updates the dividend list. |
| Agent | Ex-dividend Reminder | Sends a phone notification a week before each ex-dividend date. |
| Agent | Monthly Yield Calculator | Once a month, works out each stock's yield and the dividends received this year; if a yield falls below 4%, opens a handoff card. |
| Plugin | Dividend Yield Dashboard | One card per stock with lots, current price, yield and dividends received this year. |
| Data | Dividend Log | Details of every dividend and a yearly summary. |
| Data | Dividend List | The stocks you hold for dividends and their status (Holding or Watching). |
| Handoff card | Keep or Drop | When a stock falls to your yield threshold, asks whether to keep holding it or drop it. |

## Handoff card: where it stops to ask you

**Keep or Drop**

- When it appears: When the Monthly Yield Calculator finishes the month, any stock yielding below 4% gets a card. This time it was Mega Financial: 3.3% on the closing price, 4.6% on your cost.
- What the card shows:
  - Which stock and its yield, worked out on both the current price and your cost
  - Evidence: the dividend records and data used for the yield
  - What to do: type or say your instructions
- What you can press:
  - **Drop from dividend list**
  - **Keep holding**
  - **Skip**: no decision this time

![The actual handoff card: decide whether to drop Mega Financial (2886), yielding 3.3%, from the dividend list, with the options Drop from list and Keep holding](images/card.webp)

## Screen drafts

Drafts show what the screens will look like. The stocks and numbers in them only fill out the layout and are not recommendations. To change something, point at the draft and say it. Nothing is built until you press “Start building”.

### Dividend Yield Dashboard

![Draft of the Dividend Yield Dashboard plugin: yield cards for three stocks and the keep-or-drop page for one of them](images/draft-1.webp)

The first screen has one card per stock with lots, current price, yield and dividends received this year; anything below 4% is marked in red. The second screen opens that stock and lets you switch between yield on the current price and yield on your cost, then choose “Keep holding” or “Move to watching”.

## Doing it by hand vs. with CubeLV

| | By hand | With CubeLV |
|---|---|---|
| Recording dividends | After each payment, open your bankbook or broker app and copy it into a spreadsheet. | The Dividend Recorder logs the actual amount of every payment based on your lots. |
| Ex-dividend reminders | Look up ex-dividend dates yourself and put them in your calendar. | The Ex-dividend Reminder sends you a push notification a week before. |
| Working out yield | Recalculate every month from the current price and dividends, and often forget. | The Monthly Yield Calculator does it every month, on both the current price and your cost. |
| Whether to keep holding | You only think to check once you notice the yield has dropped. | When a stock falls to your threshold you get a handoff card, and you press “Keep holding” or “Move to watching”. |

## What it does not do

- It does not buy or sell for you, or suggest which stocks to hold.
- Yield is based on the platform's closing prices and dividend announcements; dividends not yet announced are not counted.
- You enter your cost in the holdings ledger yourself. If you leave it blank, yield on cost uses a reference price.

## Source and license

- Use case page: https://cubelv.com/en/use-cases/dividend-tracker/
- Traditional Chinese version: https://cubelv.com/use-cases/dividend-tracker/
- Screenshots: from the cubelv.com use case page; original image URLs: <https://cubelv.com/use-cases/dividend-tracker/blueprint.webp>, <https://cubelv.com/use-cases/dividend-tracker/card.webp>, <https://cubelv.com/use-cases/dividend-tracker/draft-1.webp>
- The blueprint, drafts and handoff card on this page are what CubeLV actually showed on November 18, 2026, when we sent it the original Traditional Chinese version of the sentence above from a test account.
- Text and screenshots on this page are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); credit "CubeLV (cubelv.com)". See the [root README](../README.en.md#license).

CubeLV provides tools and automation, not investment advice, and it does not place orders for you. Stocks and numbers on these screens are examples only, not recommendations. Whether to buy or sell, and what, is your own decision and your own risk.

[Back to all use cases](../README.en.md)
