import json,sqlite3
from pathlib import Path
from engine import plan,rollback
p=Path(__file__).parent; data=json.loads((p/'sample.json').read_text()); out=p.parent/'frontend'
rows=[plan(x) for x in data]; active=rollback(4,-1)
result={'scope':'Synthetic reference; no real orders or email','orders':rows,'rollback_example':{'shrinkage_pct':4,'sales_change_pct':-1,'max_shrinkage_pct':3,'min_sales_change_pct':-2,'active_model':active,'alert':'Illustrative rollback alert record; no email sent'}}
(out/'results.json').write_text(json.dumps(result,indent=2)); (out/'active-model.json').write_text(json.dumps({'active_model':active}))
with sqlite3.connect(p/'forecast.sqlite') as db:
    db.execute('CREATE TABLE IF NOT EXISTS forecasts (sku TEXT, day INTEGER, qty REAL, source TEXT, PRIMARY KEY(sku,day))')
    db.executemany('INSERT OR REPLACE INTO forecasts VALUES (?,?,?,?)',[(x['sku'],i+1,q,'V4 synthetic XGBoost snapshot') for x in data for i,q in enumerate(x['forecast'])])
print(json.dumps(result,indent=2))
