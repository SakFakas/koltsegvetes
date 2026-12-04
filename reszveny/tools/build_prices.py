#!/usr/bin/env python3
"""Árfolyam-adatfájl építése Twelve Data (vagy Alpha Vantage) CSV-kből.

Használat:
  python3 build_prices.py <data/prices.json> <raw mappa>
A raw mappában lehet <SYM>.weekly.csv (get_time_series interval=1week) és <SYM>.daily.csv
(get_time_series interval=1day). A szimbólumban a pont helyett kötőjel áll (BRK.B -> BRK-B). A meglévő prices.json adatait megtartja, az újakkal
felülírja/kiegészíti. A heti sort a napi adatokból is frissíti (hét utolsó záróára).
Csak a tracked.json-ban szereplő szimbólumokat tartja meg.
"""
import csv, json, os, sys, datetime as dt

out_path, raw = sys.argv[1], sys.argv[2]
base = os.path.dirname(out_path)
tracked = json.load(open(os.path.join(base, 'tracked.json')))['symbols']
try:
    data = json.load(open(out_path))
except Exception:
    data = {'symbols': {}}
syms = data.setdefault('symbols', {})

def read(path):
    """Alpha Vantage (vesszős, 'timestamp') és Twelve Data (pontosvesszős, 'datetime') CSV-t is olvas."""
    txt = open(path).read().strip()
    first = txt.split('\n', 1)[0]
    delim = ';' if first.count(';') > first.count(',') else ','
    r = csv.DictReader(txt.splitlines(), delimiter=delim)
    if not r.fieldnames or 'close' not in r.fieldnames:
        raise ValueError(txt[:200])
    dcol = 'timestamp' if 'timestamp' in r.fieldnames else 'datetime'
    rows = [[row[dcol][:10], round(float(row['close']), 4)] for row in r if row.get('close')]
    return sorted(rows)

def merge(old, new):
    m = {d: c for d, c in old}
    m.update({d: c for d, c in new})
    return sorted([d, c] for d, c in m.items())

five_years_ago = (dt.date.today() - dt.timedelta(days=5 * 366 + 14)).isoformat()
report = []
for s in tracked:
    e = syms.setdefault(s, {'weekly': [], 'daily': []})
    fn = s.replace('.', '-')
    wp, dp = os.path.join(raw, fn + '.weekly.csv'), os.path.join(raw, fn + '.daily.csv')
    if os.path.exists(wp):
        try: e['weekly'] = merge(e.get('weekly', []), read(wp)); report.append(s + ' heti OK')
        except Exception as ex: report.append(s + ' heti HIBA: ' + str(ex)[:80])
    if os.path.exists(dp):
        try:
            daily = read(dp)
            e['daily'] = merge(e.get('daily', []), daily)[-130:]
            # heti sor kiegészítése: minden ISO hét utolsó napi záróára
            weeks = {}
            for d, c in daily:
                y, w, _ = dt.date.fromisoformat(d).isocalendar()
                weeks[(y, w)] = [d, c]
            wk = {tuple(dt.date.fromisoformat(d).isocalendar()[:2]): [d, c] for d, c in e.get('weekly', [])}
            wk.update(weeks)
            e['weekly'] = sorted(wk.values())
            report.append(s + ' napi OK')
        except Exception as ex: report.append(s + ' napi HIBA: ' + str(ex)[:80])
    e['weekly'] = [r for r in e.get('weekly', []) if r[0] >= five_years_ago]
for s in list(syms):
    if s not in tracked: del syms[s]
data['updated'] = dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
json.dump(data, open(out_path, 'w'), separators=(',', ':'))
print('\n'.join(report))
