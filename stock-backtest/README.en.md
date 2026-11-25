# Stock backtest: Test your screening rules without writing code

[繁體中文](README.md) ｜ English

Describe it in one sentence and CubeLV builds a Taiwan stock backtesting app: it backtests your screening rules over the past three years, reports win rate, return and maximum drawdown, reruns when the rules change and asks on a handoff card before switching to new rules. With the actual blueprint and drafts.

Say your rules and you can backtest them. CubeLV builds a backtesting app that keeps every run as its own card, so you can compare win rate, return and maximum drawdown side by side. You decide whether new rules replace the old ones.

> Text and screenshots on this page are copied from the CubeLV use case page https://cubelv.com/en/use-cases/stock-backtest/ .

## The sentence sent to CubeLV

```text
Backtest my screening rules over the past three years and tell me the win rate, return and maximum drawdown. Rerun it whenever I change the rules, and ask me before switching to the new rules.
```

### The CEO asked these first

Where there was a recommended option, we picked it. Where there was none, we left it to the CEO. You can also type your own answer.

1. What are your current screening rules? Type them here, or tell me where they are saved.
   - Typed: revenue up 20% or more year over year, a P/E of 15 or below and net buying by foreign institutional investors over the last 5 days
2. For win rate and return, what counts as one trade?
   - Picked: Each position held for 20 trading days counts as one trade

## The blueprint it built

The blueprint is the structure of the whole app: which agent does each step, where the data is kept and which step stops to wait for you. Once the app is built, this is your map of it.

The screenshots are real captures of CubeLV in its Traditional Chinese interface; the names and descriptions on this page are translations.

CubeLV named this app “Screening rule backtester”: 1 agent, 1 plugin, 1 data set, 1 kind of handoff card.

![The blueprint CubeLV drew for “Screening rule backtester”: a Backtest Researcher agent, a Backtest Center plugin, Backtest Reports and a Rule Confirmation handoff card](images/blueprint.webp)

| Kind | Name | What it does |
|---|---|---|
| Data source | Taiwan stock price history and financials | Three years of prices and financials for TWSE- and TPEx-listed stocks. |
| Agent | Backtest Researcher | Backtests your rules over the past three years and writes win rate, return and maximum drawdown into the Backtest Center and Backtest Reports. When the rules change, it hands you the new rules to confirm. |
| Plugin | Backtest Center | One card per backtest; open one for details, or change the rules and rerun from the bottom right. |
| Data | Backtest Reports | The rules, period and results of each backtest. |
| Handoff card | Rule Confirmation | Asks whether to switch to the new rules; it reruns with them only if you approve. |

## Handoff card: where it stops to ask you

**Rule Confirmation**

- When it appears: When you say you want to change the rules, the Backtest Researcher writes up the new rules on a card under “To review”.
- What the card shows:
  - Which rules changed
  - The backtest period and how each trade is counted
  - What to do: type or say your instructions
- What you can press:
  - **Approve**: rerun the backtest with the new rules
  - **Don't switch**: keep the current rules
  - **Skip**: no decision this time

## Screen drafts

Drafts show what the screens will look like. The stocks and numbers in them only fill out the layout and are not recommendations. To change something, point at the draft and say it. Nothing is built until you press “Start building”.

### Backtest Center

![Draft of the Backtest Center plugin: one card per backtest with its rules, win rate, return and maximum drawdown](images/draft-1.webp)

One card per backtest, showing the rules used, win rate, return and maximum drawdown; open a card to see every trade. The “+” at the bottom right runs it again with new rules.

## Doing it by hand vs. with CubeLV

| | By hand | With CubeLV |
|---|---|---|
| Setting the rules | Fill in field after field in backtesting software, or write code. | Say the rules in one sentence; the CEO first checks how each trade should be counted. |
| Running the backtest | Set everything up and run it again every time. | The Backtest Researcher tests the rules over the past three years and writes the results into the Backtest Center. |
| Comparing | Old and new results sit in different files and are hard to compare side by side. | Every backtest is kept as its own card, with win rate, return and maximum drawdown side by side. |
| Switching rules | You decide after reading, and there is no record of the switch. | A handoff card asks whether to switch to the new rules. It reruns only when you approve, and everything stays on record. |

## What it does not do

- Backtests use past data. The results do not predict future returns.
- The platform runs backtests of the “enter when the rules are met, exit after holding a set number of days” kind. It does not support portfolio backtests that rebalance every month (the CEO said so up front this time).
- It does not place orders, or say which set of rules is sure to make money.

## Source and license

- Use case page: https://cubelv.com/en/use-cases/stock-backtest/
- Traditional Chinese version: https://cubelv.com/use-cases/stock-backtest/
- Screenshots: from the cubelv.com use case page; original image URLs: <https://cubelv.com/use-cases/stock-backtest/blueprint.webp>, <https://cubelv.com/use-cases/stock-backtest/draft-1.webp>
- The questions, blueprint and drafts on this page are what CubeLV actually showed on November 18, 2026, when we sent it the original Traditional Chinese version of the sentence above from a test account.
- Text and screenshots on this page are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); credit "CubeLV (cubelv.com)". See the [root README](../README.en.md#license).

CubeLV provides tools and automation, not investment advice, and it does not place orders for you. Stocks and numbers on these screens are examples only, not recommendations. Whether to buy or sell, and what, is your own decision and your own risk.

[Back to all use cases](../README.en.md)
