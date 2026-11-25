# Institutional flow screen: Find stocks investment trusts keep buying while foreign investors buy too

[繁體中文](README.md) ｜ English

Describe it in one sentence and CubeLV builds an institutional flow screening app: after every close it finds stocks that investment trusts (Taiwan&#x27;s domestic fund managers) have net bought three days in a row while foreign institutional investors are also buying, leaves out thinly traded ones and asks on a handoff card before adding any to your watchlist. With the actual blueprint, drafts and handoff card.

Going through the daily institutional trading tables to find buying streaks takes time. CubeLV builds an app that screens by itself after the close. It lists only stocks that investment trusts (Taiwan's domestic fund managers) keep buying, that foreign institutional investors are also buying and that trade enough volume, and they go on your watchlist only when you say yes.

> Text and screenshots on this page are copied from the CubeLV use case page https://cubelv.com/en/use-cases/institutional-investors-screener/ .

## The sentence sent to CubeLV

```text
Every day after the close, find stocks that investment trusts have net bought three days in a row and that foreign investors are also buying. Leave out thinly traded ones, and ask me before adding any to my watchlist.
```

### The CEO asked these first

Where there was a recommended option, we picked it. Where there was none, we left it to the CEO. You can also type your own answer.

1. When the system finds stocks that meet the rules, what do you want to see first?
   - Left to the CEO: a daily list with how many days in a row investment trusts have bought, how many lots (1 lot = 1,000 shares) foreign investors bought, and volume
2. How do you want to define “thinly traded”?
   - Left to the CEO: anything averaging 1,000 lots a day or less is left out

## The blueprint it built

The blueprint is the structure of the whole app: which agent does each step, where the data is kept and which step stops to wait for you. Once the app is built, this is your map of it.

The screenshots are real captures of CubeLV in its Traditional Chinese interface; the names and descriptions on this page are translations.

CubeLV named this app “Investment trust and foreign dual buying”: 2 agents, 1 plugin, 1 data set, 1 kind of handoff card.

![The blueprint CubeLV drew for “Investment trust and foreign dual buying”: two agents (Flow Screening Researcher and Watchlist Keeper), a Dual-buy Candidates Board plugin and a Dual-buy Candidate handoff card](images/blueprint.webp)

| Kind | Name | What it does |
|---|---|---|
| Data source | Taiwan institutional trading data | Net buying and selling by the three major institutional investor groups (foreign investors, investment trusts and dealers) and volume, published after each close. |
| Agent | Flow Screening Researcher | At 18:30 every day, finds stocks that investment trusts bought three days in a row, that foreign investors are also buying and that average 1,000 lots a day or more, then writes them onto the board and hands over the candidates. |
| Agent | Watchlist Keeper | Once you approve, adds it to your watchlist and writes a watch note. |
| Plugin | Dual-buy Candidates Board | Today's candidates, sorted by foreign net buying; tap one to see its close, 10-day trend and flow figures. |
| Data | Dual-buy Watch Notes | The stocks added to the watchlist and their institutional flows at the time. |
| Handoff card | Dual-buy Candidate | Each candidate stops to ask whether to add it to your watchlist. |

## Handoff card: where it stops to ask you

**Dual-buy Candidate**

- When it appears: The Flow Screening Researcher hands over candidates at 18:30 every day, one card per stock, under “To review”. The first run after building produced 7 cards.
- What the card shows:
  - Which stock, its industry, closing price and change
  - How many days in a row investment trusts have bought, and how many lots foreign investors bought
  - The day's volume and 20-day average volume
- What you can press:
  - **Add to watchlist**: the Watchlist Keeper adds it and writes a watch note
  - **Skip**: don't add this one for now

![The actual handoff card: one candidate with its investment trust buying streak, foreign net buying, daily volume and 20-day average volume, asking whether to add it to the watchlist or skip it](images/card.webp)

## Screen drafts

Drafts show what the screens will look like. The stocks and numbers in them only fill out the layout and are not recommendations. To change something, point at the draft and say it. Nothing is built until you press “Start building”.

### Dual-buy Candidates Board

![Draft of the Dual-buy Candidates Board plugin: today's dual-buy candidates and one stock's flow figures](images/draft-1.webp)

The first screen shows today's dual-buy candidates after the close, with the screening rules and volume threshold at the top. Each stock lists how many days in a row investment trusts have bought, foreign net buying and volume, and you can press “Watch” or “Skip” right there. The second screen opens one stock with its close, 10-day trend and flow figures to help you decide.

## Doing it by hand vs. with CubeLV

| | By hand | With CubeLV |
|---|---|---|
| Finding streaks | After every close, go through the institutional trading tables and count how many days investment trusts bought each stock. | The Flow Screening Researcher works it out after the close. |
| Checking foreign investors | Then check whether foreign investors were buying too. | Both are compared in the same data, and a stock is listed only when both are buying. |
| Leaving out thin trading | Check the volume again yourself. | Anything averaging 1,000 lots a day or less is left out automatically; ask the CEO to change the threshold. |
| Deciding to follow | Copy it into your watchlist, with no record of why you added it. | One handoff card per stock; it is added only when you approve, and the watch note is kept. |

## What it does not do

- It does not trade along with institutional investors for you, or say which stock will go up.
- Institutional trading is published only after each close, so the screen uses after-close data, not intraday data.
- You set the rules and thresholds; tell the CEO any time to change them.

## A minimal version you can run yourself

[`example/`](example/) has a small Python program you can run: after each trading day's close it uses open data from the Taipei Exchange (TPEx) on Taiwan's government open data platform to find **TPEx-listed stocks** that investment trusts have net bought for three or more days in a row, that foreign investors also net bought that day, and that averaged 1,000 lots (1 lot = 1,000 shares) or more over the last 20 trading days, then writes a Markdown report. GitHub Actions runs it at 18:30 Taipei time on every trading day; the latest report is [`example/reports/latest.md`](example/reports/latest.md).

It only screens and writes the report. If you want it without writing code, running every day by itself, and stopping to ask you when a decision is needed (whether to add a stock to your watchlist), send the sentence above to [CubeLV](https://cubelv.com/en/use-cases/institutional-investors-screener/).

## Source and license

- Use case page: https://cubelv.com/en/use-cases/institutional-investors-screener/
- Traditional Chinese version: https://cubelv.com/use-cases/institutional-investors-screener/
- Screenshots: from the cubelv.com use case page; original image URLs: <https://cubelv.com/use-cases/institutional-investors-screener/blueprint.webp>, <https://cubelv.com/use-cases/institutional-investors-screener/card.webp>, <https://cubelv.com/use-cases/institutional-investors-screener/draft-1.webp>
- The questions, blueprint, drafts and handoff card on this page are what CubeLV actually showed on November 18, 2026, when we sent it the original Traditional Chinese version of the sentence above from a test account.
- Text and screenshots on this page are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); credit "CubeLV (cubelv.com)". See the [root README](../README.en.md#license).

CubeLV provides tools and automation, not investment advice, and it does not place orders for you. Stocks and numbers on these screens are examples only, not recommendations. Whether to buy or sell, and what, is your own decision and your own risk.

[Back to all use cases](../README.en.md)
