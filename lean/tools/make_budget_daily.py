#!/usr/bin/env python3
"""DB_BUDGET_DAILY (Google Sheet values JSON) -> lean/data/budget_daily.json
columns: date, site_code, site_name, week, forecast_admits_day, budget_kwh, actual_admits, flex_budget_kwh
usage: make_budget_daily.py <get_values.json> [out.json]"""
import json,sys,pathlib
ROOT=pathlib.Path(__file__).resolve().parents[1]
src=json.load(open(sys.argv[1]));v=src['values'] if isinstance(src,dict) else src
out=pathlib.Path(sys.argv[2]) if len(sys.argv)>2 else ROOT/'data/budget_daily.json'
num=lambda x:(None if x in(None,'') else float(str(x).replace(',','').strip()))
h=[(c or '').strip().lower() for c in v[0]]
ix={n:h.index(n) for n in('date','site_code','budget_kwh')}
fa=h.index('forecast_admits_day') if 'forecast_admits_day' in h else None
dates=[];V={};A={}
for r in v[1:]:
    if len(r)<=ix['budget_kwh'] or not r[ix['date']]:continue
    d=r[ix['date']];k=str(int(float(r[ix['site_code']])))
    if d not in dates:dates.append(d)
    j=dates.index(d);b=num(r[ix['budget_kwh']])
    V.setdefault(k,[None]*0);V[k]+= [None]*(j+1-len(V[k]));V[k][j]=None if b is None else round(b,1)
    if fa is not None:
        A.setdefault(k,[]);A[k]+=[None]*(j+1-len(A[k]));A[k][j]=num(r[fa])
n=len(dates)
for k in V:V[k]+=[None]*(n-len(V[k]))
json.dump({'dates':dates,'v':V,'a':A},open(out,'w'),separators=(',',':'))
print(out,len(V),'sites',dates[0],dates[-1],n,'days; month sum',round(sum(sum(x or 0 for x in a) for a in V.values())))
