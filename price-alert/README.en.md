# Stock price alerts: Get notified when a stock falls to your price, with the reason already looked up

[繁體中文](README.md) ｜ English

Describe it in one sentence and CubeLV builds a price alert app: during the session it checks your watchlist every 5 minutes, sends a push alert when a stock falls to your price or drops more than 5% in a day, adds that day&#x27;s news and institutional trading and asks before changing an alert price. With the actual blueprint and drafts.

A broker app's price alert only tells you the price was hit. CubeLV builds an app that wakes an agent when it happens. The agent first checks whether it is a real break or a false trigger, looks up that day's news and trading by the three major institutional investor groups (foreign investors, investment trusts and dealers), then notifies you.

> Text and screenshots on this page are copied from the CubeLV use case page https://cubelv.com/en/use-cases/price-alert/ .

## The sentence sent to CubeLV

```text
Notify me when a watchlist stock falls to the price I set or drops more than 5% in a day, with that day's news and institutional trading. Ask me before changing an alert price.
```

### The CEO asked these first

Where there was a recommended option, we picked it. Where there was none, we left it to the CEO. You can also type your own answer.

1. Your watchlist and holdings ledger are both empty right now. Which stocks should go in first?
   - Typed: notify me if TSMC (2330) falls to NT$1,000, Hon Hai (2317) to NT$200 or MediaTek (2454) to NT$1,200
2. Your alert prices (TSMC NT$1,000, Hon Hai NT$200, MediaTek NT$1,200) are all well below the current prices. Keep them as given, or move them closer to the current price?
   - Picked: Use the prices I gave

## The blueprint it built

The blueprint is the structure of the whole app: which agent does each step, where the data is kept and which step stops to wait for you. Once the app is built, this is your map of it.

The screenshots are real captures of CubeLV in its Traditional Chinese interface; the names and descriptions on this page are translations.

CubeLV named this app “Watchlist drop alerts”: 2 agents, 1 plugin, 1 data set; the decision left to you is whether to change an alert price.

![The blueprint CubeLV drew for “Watchlist drop alerts”: a Price Break Monitor plugin, two agents (Drop Analyst and Institutional Tracker) and a Price Break Alert Log](images/blueprint.webp)

| Kind | Name | What it does |
|---|---|---|
| Data source | Taiwan stock quotes, news and institutional trading | Intraday quotes, that day's news and net buying and selling by institutional investors. |
| Agent | Drop Analyst | When woken, first checks whether it is a real break or a false trigger, then looks up that day's news and institutional trading, writes an alert record and sends it to you. |
| Agent | Institutional Tracker | At 15:30 every day, sums up institutional trading and news for your watchlist; if an alert price may need changing, it stops to ask you. |
| Plugin | Price Break Monitor | Checks prices every 5 minutes during the session and wakes the Drop Analyst when a stock falls to its alert price or drops more than 5% in a day. Shows how far each stock is from its alert price; tap one to change the price. |
| Data | Price Break Alert Log | Every alert and the analysis at the time. |

## Handoff card: where it stops to ask you

**Change the alert price?**

- When it appears: The blueprint draws this step as the stop called “You (push notifications and alert price changes)”. A break is pushed straight to your phone. When the Institutional Tracker finishes at 15:30 each day and thinks an alert price should change, it stops to ask you.
- What the card shows:
  - Which stock, its current price and alert price
  - That day's news and institutional trading
  - What to do: type or say your instructions
- What you can press:
  - **Change**: keep watching at the new price you give
  - **Don't change**: keep the current alert price
  - **Skip**: no decision this time

## Screen drafts

Drafts show what the screens will look like. The stocks and numbers in them only fill out the layout and are not recommendations. To change something, point at the draft and say it. Nothing is built until you press “Start building”.

### Price Break Monitor · Day to day

![Draft of the Price Break Monitor plugin: how far each watchlist stock is from its alert price, and the screen for changing one alert price](images/draft-1.webp)

Each stock shows its current price, alert price and distance to it, and a one-day drop of more than 5% is also marked on the card. Tap a stock to change its alert price, resume monitoring only once it climbs back above a set price, or pause monitoring.

### Price Break Monitor · After a break

![Draft of the Price Break Monitor plugin: the push notification after a trigger and the alert record written by the Drop Analyst](images/draft-2.webp)

What the push notification says when a stock breaks its price, and the record the Drop Analyst writes: whether it was a false trigger, that day's news, institutional trading and its own reading.

## Doing it by hand vs. with CubeLV

| | By hand | With CubeLV |
|---|---|---|
| Setting alerts | Set a price alert for each stock in your broker app. | Set every price in one sentence, and drops of more than 5% in a day are watched too. |
| After the alert | You only know the price was hit, and still have to find out why it fell. | The Drop Analyst looks up that day's news and institutional trading and sends them with the alert. |
| False triggers | A brief dip at the open sets it off, and you worry for nothing. | It checks whether the break is real first, and alerts only once per drop. |
| Changing alert prices | You change them when you remember, and often set them and forget. | The Institutional Tracker reviews after the close and stops to ask whether an alert price should change. |

## What it does not do

- It does not place orders or tell you whether to buy or sell after a drop.
- It checks prices every 5 minutes during the session, not tick by tick, so alerts can lag a few minutes in fast moves.
- You set the alert prices. It alerts at your prices and does not judge whether they make sense.

## Source and license

- Use case page: https://cubelv.com/en/use-cases/price-alert/
- Traditional Chinese version: https://cubelv.com/use-cases/price-alert/
- Screenshots: from the cubelv.com use case page; original image URLs: <https://cubelv.com/use-cases/price-alert/blueprint.webp>, <https://cubelv.com/use-cases/price-alert/draft-1.webp>, <https://cubelv.com/use-cases/price-alert/draft-2.webp>
- The questions, blueprint and drafts on this page are what CubeLV actually showed on November 18, 2026, when we sent it the original Traditional Chinese version of the sentence above from a test account.
- Text and screenshots on this page are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); credit "CubeLV (cubelv.com)". See the [root README](../README.en.md#license).

CubeLV provides tools and automation, not investment advice, and it does not place orders for you. Stocks and numbers on these screens are examples only, not recommendations. Whether to buy or sell, and what, is your own decision and your own risk.

[Back to all use cases](../README.en.md)
