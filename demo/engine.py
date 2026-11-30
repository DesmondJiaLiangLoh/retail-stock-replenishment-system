import math

def plan(p):
    f=p['forecast']; lead=p['lead']; life=p['life']; pack=p['pack']
    if not isinstance(lead,int) or not isinstance(life,int) or lead<0 or life<1 or pack<=0 or min(p['stock'],p['transit'],p['safety'],p['cap'],*f)<0 or lead+1>len(f):
        raise ValueError('Invalid planning inputs or insufficient forecast horizon')
    demand=sum(f[:lead+1]); available=p['stock']+p['transit']; target=demand+p['safety']
    shelf=sum(f[:min(life,len(f))]) if life<len(f) else float('inf')
    need=max(0,target-available); limit=max(0,min(p['cap'],shelf-available))
    qty=min(math.ceil(need/pack),math.floor(limit/pack))*pack
    return dict(sku=p['sku'],name=p['name'],demand=round(demand,2),recommended=qty,exception=qty+available+1e-9<target or available>shelf or p['stock']<sum(f[:lead]))

def rollback(shrinkage,sales,max_shrinkage=3,min_sales=-2):
    # Fictional definitions: shrinkage rate and sales change vs baseline, percent.
    return 'base-best' if shrinkage>max_shrinkage or sales<min_sales else 'tuned'
