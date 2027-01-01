#!/usr/bin/env python3
"""Independent integer verifier; no search engine, no dependencies."""
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path

BASE=Path(__file__).resolve().parent
NUM,DEN=38063623,100000000
OEIS_1_33=(1,1,2,2,3,3,3,4,4,5,5,5,6,6,6,7,7,8,8,8,9,9,10,10,10,11,11,11,12,12,13,13,13)

def require(ok,msg):
    if not ok: raise ValueError(msg)

def profile(s,n):
    require(len(s)==2*n and set(s)<=set('+-') and s.count('+')==s.count('-')==n,'invalid partition')
    a=[i for i,c in enumerate(s) if c=='+']
    b=[i for i,c in enumerate(s) if c=='-']
    h=Counter(i-j for i in a for j in b)
    require(sum(h.values())==n*n and h[0]==0,'mass/lag zero')
    return h

def verify_record(r,n):
    require(r['n']==n,'dimension')
    s=r['sequence']; h=profile(s,n)
    t=(NUM*n+DEN-1)//DEN
    e=max(h.values()); p=sum(max(v-t,0)**2 for v in h.values())
    require(e>=t,'contradicts cited lower bound')
    require((t,e,p,sum(v==e for v in h.values()),n*n)==(r['lower'],r['upper'],r['penalty'],r['peaks'],r['mass']),'metrics')
    require(hashlib.sha256((s+'\n').encode('ascii')).hexdigest()==r['sha256_lf'],'hash')
    if n<=33: require(e==OEIS_1_33[n-1],'OEIS comparison')
    status='exact_by_Samar_bound' if t==e else 'matches_OEIS_reported_value' if n<=33 else 'upper_bound_only'
    require(r['proof_status']==status,'classification')
    return status

def main():
    rows=[json.loads(s) for s in (BASE/'data/witnesses.jsonl').read_text().splitlines()]
    require(len(rows)==108,'coverage')
    counts=Counter(verify_record(r,n) for n,r in enumerate(rows,1))
    with (BASE/'data/inventory.csv').open(newline='') as f:
        table=list(csv.DictReader(f))
    require(len(table)==108,'CSV coverage')
    for r,c in zip(rows,table):
        require({k:str(v) for k,v in r.items() if k!='sequence'}==c,'CSV/JSONL mismatch')
    require(counts=={'exact_by_Samar_bound':44,'matches_OEIS_reported_value':8,'upper_bound_only':56},'categories')
    beyond=[(r['n'],r['upper']) for r in rows if r['n']>33 and r['proof_status']=='exact_by_Samar_bound']
    require(len(beyond)==19,'sparse exact extension')
    # Deliberately malformed partition and score.
    r=dict(rows[37]);r['sequence']='+'+r['sequence'][1:] if r['sequence'][0]=='-' else '-'+r['sequence'][1:]
    for bad in (r,dict(rows[37],upper=rows[37]['upper']+1)):
        try:verify_record(bad,38)
        except ValueError:pass
        else:raise RuntimeError('negative control accepted')
    print('WITNESSES=108 MASS_SUM='+str(sum(r['mass'] for r in rows)))
    print('COUNTS',dict(counts))
    print('EXACT BEYOND 33',beyond)
    print('NEGATIVE CONTROLS: 2/2 PASS')
    print('PASS: integer witness checks and cited-bound arithmetic; not a replay of Samar\'s proof or historical exclusions.')
if __name__=='__main__':main()
