# 台股每日自動化流程範例

繁體中文 ｜ [English](README.en.md)

有沒有工具可以每天自動做台股的盤前分析、盤後報告、AI 選股、法人籌碼篩選、主動式 ETF 持股比對、到價提醒、存股配息追蹤？這個 repo 收了 10 個每天自己跑的投資流程範例：每個都附上實際送給 [CubeLV](https://cubelv.com/use-cases/) 的一句話，和它做出來的藍圖（哪個 agent 做哪一步、幾點跑）與交件卡（哪一步停下來等你決定）。其中「法人籌碼選股」另外附一支能自己跑的 Python 程式，GitHub Actions 每個交易日收盤後篩出投信連買、外資同步買超的上櫃股票，最新報告在 [`reports/latest.md`](institutional-investors-screener/example/reports/latest.md)。

工具和自動化，不是投資建議；不下單。

## 10 個情境

| 情境 | 送給 CubeLV 的那句話 | 交件卡（停下來問你的那一步） |
|---|---|---|
| [AI 選股](ai-stock-screener/) | 每天開盤前照我的條件選台股：營收年增兩成以上、本益比 15 倍以下，新進榜的先研究，加入觀察名單前先問我 | 選股候選 |
| [法人籌碼選股](institutional-investors-screener/)（附[可以自己跑的程式](institutional-investors-screener/example/)） | 每天收盤後找出投信連續買超三天、外資也在買的股票，排除成交量太小的，要不要加進觀察名單先問我 | 雙買候選 |
| [美股選股](us-stock-screener/) | 每天美股開盤前照我的條件篩美股：市值一百億美元以上、連續配息十年，新進榜的先研究，加入觀察名單前先問我 | 放進觀察名單 |
| [台股盤前分析](pre-market-brief/) | 每個交易日早上 8 點，把美股收盤、台指期夜盤和我持股的新聞整理成一頁推給我，持股有重大消息的，要不要深入研究先問我 | 深入研究確認 |
| [台股盤後分析](after-market-review/) | 每天收盤後整理大盤、類股強弱和我自選股的漲跌原因，晚上 6 點前寫好盤後報告，自選股單日漲跌超過 5% 的，要不要深入研究先問我 | 盤後快照待決定 |
| [存股追蹤](dividend-tracker/) | 我在存 0056、00878、兆豐金各 10 張，每次配息幫我記下來，除息前一週提醒我，每月算一次殖利率和今年領到的股利，殖利率掉到 4% 以下的，要不要移出存股名單先問我 | 存股去留決定 |
| [主動式 ETF 持股變化](active-etf-holdings/) | 每天收盤後比對主動式 ETF 公布的持股，新買進、加碼、出清的列給我，連續三天被加碼的先研究，要不要加進觀察名單先問我 | 加碼研究待決 |
| [股票到價提醒](price-alert/) | 我的自選股跌到我設的價位、或單日跌超過 5% 就通知我，附上當天的新聞和法人買賣，要不要調整提醒價先問我 | 要不要調提醒價 |
| [股票回測](stock-backtest/) | 把我的選股條件回測過去三年，告訴我勝率、報酬和最大回撤，條件改了就重跑一次，要不要換成新條件先問我 | 條件確認 |
| [交易日誌](trading-journal/) | 我每筆買賣都要記理由，成交後用一張卡問我買賣的理由，每週五整理這週的交易、賺賠和有沒有照計畫做 | 買賣理由 |

每個資料夾都有：

- 這個流程做什麼
- 實際送給 CubeLV 的那句話，和 CubeLV 先問了哪幾題
- 做出來的藍圖：哪個 agent 做哪一步、幾點跑、資料存在哪裡
- 交件卡：哪一步停下來問人、卡上有什麼、可以按什麼
- 藍圖、草稿與交件卡的截圖（取自 cubelv.com 情境頁）
- 對應的 CubeLV 情境頁連結

內容照抄 [cubelv.com 投資情境頁](https://cubelv.com/use-cases/)，是 2026 年 11 月 18 日用測試帳號把那句話送進 CubeLV 的實際畫面；畫面裡的股票與數字只是示範。

## 可以自己跑的範例

[`institutional-investors-screener/example/`](institutional-investors-screener/example/)：上櫃投信連續買超三天以上、外資當天也買超、日均量 1,000 張以上的股票篩選。

- Python 標準函式庫，不用裝套件：`python3 institutional-investors-screener/example/screen.py`
- [GitHub Actions](.github/workflows/institutional-screener.yml) 每個交易日 18:30（台北時間）自動跑，報告 commit 回 repo
- 資料來源：財團法人中華民國證券櫃檯買賣中心，經政府資料開放平臺（[11856](https://data.gov.tw/dataset/11856)、[11370](https://data.gov.tw/dataset/11370)）提供，依[政府資料開放授權條款－第1版](https://data.gov.tw/license)提供

想要不寫程式、每天自己跑、需要人決定時停下來問，就用 CubeLV 那句話做。

## CubeLV 是什麼

[CubeLV](https://cubelv.com/) 用一句話做出每天自己跑的 App：先問清楚、畫藍圖和草稿，你按「開始建立」才做；做好之後 agent 照排程做事，需要你決定的地方用交件卡停下來問你。上面 10 個是實際做出來的投資例子；你的投資功課不在這裡面，也可以用自己的話講一句要每天做的事。

## 免責

工具和自動化，不是投資建議；不下單。CubeLV 提供工具與自動化，不提供投資建議，也不會替你下單。畫面與報告裡的股票與數字只是示範，不代表推薦；要不要買賣、買賣什麼，都由你自己判斷並承擔風險。

## 授權

- 程式（`*.py` 與 GitHub Actions workflow）：[MIT](LICENSE)
- 文字與截圖：[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.zh-hant)，轉載請標示「CubeLV（cubelv.com）」
- `institutional-investors-screener/example/data/` 的資料與自動產生的報告：來自證券櫃檯買賣中心的開放資料，依[政府資料開放授權條款－第1版](https://data.gov.tw/license)
