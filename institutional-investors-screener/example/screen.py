"""上櫃股票投信連買、外資同步買超篩選。

資料來源：財團法人中華民國證券櫃檯買賣中心，經政府資料開放平臺提供
（資料集 11856「上櫃股票三大法人買賣明細資訊」、11370「上櫃股票行情」），
依政府資料開放授權條款－第1版提供：https://data.gov.tw/license

只用 Python 標準函式庫。用法：

    python3 screen.py                      # 預設條件，報告寫到 reports/
    python3 screen.py --min-streak 5 --min-avg-lots 2000

本程式是工具，不是投資建議，也不會下單。
"""

import argparse
import csv
import datetime as dt
import io
import pathlib
import re
import ssl
import sys
import time
import urllib.request

INSTI_URL = ('https://www.tpex.org.tw/web/stock/3insti/DAILY_TradE/'
             '3itrade_hedge_result.php?l=zh-tw&se=EW&t=D&o=data')
QUOTES_URL = ('https://www.tpex.org.tw/web/stock/aftertrading/DAILY_CLOSE_quotes/'
              'stk_quote_result.php?l=zh-tw&o=data')

TAIPEI = dt.timezone(dt.timedelta(hours=8))
STOCK_CODE = re.compile(r'^\d{4}$')
HERE = pathlib.Path(__file__).resolve().parent
VOLUME_DAYS = 20

# 櫃買中心的憑證鏈過不了 Python 3.13 起預設的嚴格 X.509 檢查（缺 Subject Key Identifier），
# 這裡只關掉嚴格旗標，憑證與主機名稱照常驗證。
SSL_CONTEXT = ssl.create_default_context()
SSL_CONTEXT.verify_flags &= ~getattr(ssl, 'VERIFY_X509_STRICT', 0)
LOOKBACK_TRADING_DAYS = 10


def fetch_csv(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'tw-stock-automation-examples/1.0'})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=60, context=SSL_CONTEXT) as resp:
                text = resp.read().decode('utf-8-sig')
            return list(csv.DictReader(io.StringIO(text)))
        except Exception as e:  # noqa: BLE001
            if attempt == 3:
                raise
            print(f'retry {url}: {e}', file=sys.stderr)
            time.sleep(5 * (attempt + 1))


def roc(date):
    return f'{date.year - 1911}/{date.month:02d}/{date.day:02d}'


def from_roc(s):
    return dt.date(int(s[:-4]) + 1911, int(s[-4:-2]), int(s[-2:]))


def num(s):
    s = (s or '').replace(',', '').strip()
    try:
        return float(s)
    except ValueError:
        return None


def institutional_days(today):
    """往回抓最近 LOOKBACK_TRADING_DAYS 個有資料的交易日，新的在前。"""
    days = []
    day = today
    while len(days) < LOOKBACK_TRADING_DAYS and (today - day).days < 31:
        rows = fetch_csv(f'{INSTI_URL}&d={roc(day)}')
        rows = [r for r in rows if r.get('代號')]
        if rows:
            days.append((from_roc(rows[0]['資料日期']), {r['代號'].strip(): r for r in rows}))
        day -= dt.timedelta(days=1)
        time.sleep(1)
    if not days:
        sys.exit('最近一個月沒有抓到上櫃三大法人資料')
    return days


def save_volume(quotes, date):
    """把當天上櫃股票的成交股數存一份，保留最近 VOLUME_DAYS 個交易日，用來算日均量。"""
    vol_dir = HERE / 'data' / 'volume'
    vol_dir.mkdir(parents=True, exist_ok=True)
    path = vol_dir / f'{date.isoformat()}.csv'
    with path.open('w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['date', 'code', 'name', 'close', 'change', 'volume_shares'])
        for q in quotes:
            code = q['代號'].strip()
            if STOCK_CODE.match(code):
                w.writerow([date.isoformat(), code, q['名稱'].strip(), q['收盤'].strip(),
                            q['漲跌'].strip(), q['成交股數'].replace(',', '').strip()])
    files = sorted(vol_dir.glob('*.csv'))
    for old in files[:-VOLUME_DAYS]:
        old.unlink()


def average_volume(until):
    vol_dir = HERE / 'data' / 'volume'
    files = [p for p in sorted(vol_dir.glob('*.csv')) if p.stem <= until.isoformat()][-VOLUME_DAYS:]
    totals, counts = {}, {}
    for p in files:
        with p.open() as f:
            for r in csv.DictReader(f):
                v = num(r['volume_shares'])
                if v is not None:
                    totals[r['code']] = totals.get(r['code'], 0) + v
                    counts[r['code']] = counts.get(r['code'], 0) + 1
    return {c: totals[c] / counts[c] for c in totals}, len(files)


def screen(days, quotes_by_code, avg_vol, min_streak, min_avg_lots):
    latest_date, latest = days[0]
    picks = []
    for code, row in latest.items():
        if not STOCK_CODE.match(code):
            continue
        streak = 0
        for _, rows in days:
            r = rows.get(code)
            if r and (num(r['投信買賣超股數']) or 0) > 0:
                streak += 1
            else:
                break
        foreign = num(row['外資及陸資買賣超股數']) or 0
        avg = avg_vol.get(code)
        if streak < min_streak or foreign <= 0 or avg is None or avg < min_avg_lots * 1000:
            continue
        q = quotes_by_code.get(code, {})
        picks.append({
            'code': code,
            'name': row['名稱'].strip(),
            'close': q.get('收盤', '').strip(),
            'change': q.get('漲跌', '').strip(),
            'streak': streak,
            'trust_lots': (num(row['投信買賣超股數']) or 0) / 1000,
            'foreign_lots': foreign / 1000,
            'vol_lots': (num(q.get('成交股數')) or 0) / 1000,
            'avg_lots': avg / 1000,
        })
    picks.sort(key=lambda p: p['foreign_lots'], reverse=True)
    return latest_date, picks


def report(date, picks, args, vol_days, streak_cap):
    lines = [
        f'# 上櫃投信連買、外資同步買超篩選：{date.isoformat()}',
        '',
        f'條件：投信連續買超 {args.min_streak} 個交易日以上、外資及陸資當天買超、'
        f'近 {vol_days} 個交易日日均量 {args.min_avg_lots:,} 張以上的上櫃股票（代號四碼），依外資買超張數排序。',
        '',
    ]
    if vol_days < VOLUME_DAYS:
        lines += [f'日均量目前用 {vol_days} 個交易日計算：成交量從本範例開始執行那天起每天累積，滿 {VOLUME_DAYS} 個交易日後固定用 {VOLUME_DAYS} 天。', '']
    if picks:
        lines += [f'共 {len(picks)} 檔。', '',
                  f'| 代號 | 名稱 | 收盤 | 漲跌 | 投信連買（天） | 投信買超（張） | 外資買超（張） | 當日成交量（張） | 日均量（張） |',
                  '|---|---|---:|---:|---:|---:|---:|---:|---:|']
        for p in picks:
            lines.append(f"| {p['code']} | {p['name']} | {p['close']} | {p['change']} | {p['streak']} | "
                         f"{p['trust_lots']:,.0f} | {p['foreign_lots']:,.0f} | {p['vol_lots']:,.0f} | {p['avg_lots']:,.0f} |")
        lines += ['', f'投信連買天數最多往回看 {streak_cap} 個交易日，顯示 {streak_cap} 代表至少 {streak_cap} 天。']
    else:
        lines.append('今天沒有符合條件的上櫃股票。')
    lines += [
        '',
        '---',
        '',
        '資料來源：財團法人中華民國證券櫃檯買賣中心，經政府資料開放平臺提供'
        '（[上櫃股票三大法人買賣明細資訊](https://data.gov.tw/dataset/11856)、'
        '[上櫃股票行情](https://data.gov.tw/dataset/11370)），'
        '依[政府資料開放授權條款－第1版](https://data.gov.tw/license)提供。',
        '',
        '這份報告由程式自動產生，是工具和自動化，不是投資建議；不下單。表上的股票不代表推薦，'
        '要不要買賣都由你自己判斷並承擔風險。',
        '',
        '想要不寫程式、每天自己跑、需要人決定時停下來問（要不要加進觀察名單），'
        '可以把這句話送進 CubeLV：「每天收盤後找出投信連續買超三天、外資也在買的股票，'
        '排除成交量太小的，要不要加進觀察名單先問我」，'
        '做法見 https://cubelv.com/use-cases/institutional-investors-screener/',
        '',
    ]
    return '\n'.join(lines)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--min-streak', type=int, default=3, help='投信至少連續買超幾個交易日（預設 3）')
    ap.add_argument('--min-avg-lots', type=int, default=1000, help='日均量至少幾張（預設 1000）')
    ap.add_argument('--out-dir', default=str(HERE / 'reports'), help='報告輸出資料夾')
    args = ap.parse_args()
    if args.min_streak > LOOKBACK_TRADING_DAYS:
        sys.exit(f'--min-streak 最多 {LOOKBACK_TRADING_DAYS}')

    today = dt.datetime.now(TAIPEI).date()
    days = institutional_days(today)
    latest_date = days[0][0]

    quotes = [q for q in fetch_csv(QUOTES_URL) if q.get('代號')]
    quotes_date = from_roc(quotes[0]['資料日期']) if quotes else None
    if quotes_date == latest_date:
        save_volume(quotes, latest_date)
        quotes_by_code = {q['代號'].strip(): q for q in quotes}
    else:
        print(f'行情資料日期 {quotes_date} 跟法人資料日期 {latest_date} 不同，這次不更新成交量', file=sys.stderr)
        quotes_by_code = {}

    avg_vol, vol_days = average_volume(latest_date)
    if not vol_days:
        sys.exit('還沒有任何一天的成交量，等行情資料更新後再跑')

    date, picks = screen(days, quotes_by_code, avg_vol, args.min_streak, args.min_avg_lots)
    text = report(date, picks, args, vol_days, len(days))
    out = pathlib.Path(args.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / f'{date.isoformat()}.md').write_text(text)
    (out / 'latest.md').write_text(text)
    print(f'{date.isoformat()}: {len(picks)} 檔，報告在 {out / "latest.md"}')


if __name__ == '__main__':
    main()
