#!/usr/bin/env python3
"""Osztalék-adatfájl építése az Alpha Vantage DIVIDENDS CSV-kből.
Használat: python3 build_dividends.py <data/dividends.json> <raw mappa>
A raw mappában <SYM>.div.csv fájlok. Az elmúlt kb. 5 év és a bejelentett jövőbeli osztalékok maradnak meg.
"""
import csv, json, os, sys, datetime as dt
out_path, raw = sys.argv[1], sys.argv[2]
try: data = json.load(open(out_path))
except Exception: data = {'items': []}
cut = (dt.date.today() - dt.timedelta(days=1900)).isoformat()
items = {(i['symbol'], i['ex']): i for i in data.get('items', [])}
for fn in os.listdir(raw):
    if not fn.endswith('.div.csv'): continue
    sym = fn[:-8].replace('-', '.')
    with open(os.path.join(raw, fn), newline='') as f:
        r = csv.DictReader(f)
        if not r.fieldnames or 'amount' not in r.fieldnames:
            print(sym, 'HIBA'); continue
        for row in r:
            ex = row['ex_dividend_date']
            if ex < cut: continue
            pay = row.get('payment_date') or ''
            items[(sym, ex)] = {'symbol': sym, 'ex': ex, 'pay': pay if pay[:1].isdigit() else None, 'amount': float(row['amount'])}
    print(sym, 'OK')
data['items'] = sorted((i for i in items.values() if i['ex'] >= cut), key=lambda i: (i['ex'], i['symbol']))
data['updated'] = dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
json.dump(data, open(out_path, 'w'), separators=(',', ':'))
