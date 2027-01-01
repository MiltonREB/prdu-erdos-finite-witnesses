#!/usr/bin/env python3
"""Audit the seven sparse terms against the OEIS A393584 snapshot of 2027-01-01.
Uses the frozen v1.1 witness file and exact arithmetic.
Prior values are reported in OEIS; this script does not replay their proofs.
No claim of exhaustive novelty.
"""
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
PRIOR = ((1,1),(2,1),(3,2),(4,2),(5,3),(6,3),(7,3),(8,4),(9,4),(10,5),(11,5),(12,5),(13,6),(14,6),(15,6),(16,7),(17,7),(18,8),(19,8),(20,8),(21,9),(22,9),(23,10),(24,10),(25,10),(26,11),(27,11),(28,11),(29,12),(30,12),(31,13),(32,13),(33,13),(35,14),(37,15),(38,15),(40,16),(43,17),(45,18),(48,19),(53,21),(56,22),(61,24),(66,26),(41,16),(46,18),(50,20),(51,20),(58,23),(69,27),(71,28),(74,29),(79,31),(82,32),(92,36))
CANDIDATES = (77,85,90,95,98,103,108)

def ceil_ratio(n, num, den):
    return (n*num + den-1)//den

def require(condition, detail):
    if not condition:
        raise ValueError(detail)

def main():
    rows = {r["n"]: r for r in map(json.loads, (ROOT/"data/witnesses.jsonl").read_text().splitlines())}
    require(set(rows) == set(range(1,109)), "Verification failed at check 25")
    prior_upper = [10**9]*109
    for n,e in PRIOR:
        prior_upper[n] = min(prior_upper[n],e)
    for n in range(1,109):
        if n>1: prior_upper[n] = min(prior_upper[n],prior_upper[n-1]+1)
        for k in range(2,108//n+1):
            prior_upper[k*n] = min(prior_upper[k*n],k*prior_upper[n])
    sparse = []
    for n in CANDIDATES:
        r = rows[n]
        s = r["sequence"]
        require(len(s)==2*n and s.count("+")==s.count("-")==n, "Verification failed at check 37")
        require(hashlib.sha256((s+"\n").encode()).hexdigest()==r["sha256_lf"], "Verification failed at check 38")
        A = [i for i,c in enumerate(s) if c=="+"]
        B = [i for i,c in enumerate(s) if c=="-"]
        h = Counter(a-b for a in A for b in B)
        e = max(h.values())
        require(sum(h.values())==n*n and h[0]==0 and e==r["upper"], "Verification failed at check 43")
        white = ceil_ratio(n,379005,1000000)
        samar = ceil_ratio(n,38063623,100000000)
        require(e==samar and prior_upper[n]>e, "Verification failed at check 46")
        sparse.append((n,e,white,samar,prior_upper[n],r["sha256_lf"]))
    target = ROOT/"supplement/oeis_sparse_20270101.csv"
    with target.open(newline="") as f:
        expected=list(csv.reader(f))
    header=["n","exact_value","White_ceiling","Samar_ceiling","OEIS_rule_upper","witness_sha256_lf"]
    require(expected==[header]+[[str(x) for x in row] for row in sparse], "Verification failed at check 52")
    for row in sparse:
        print(*row)
    print("SEVEN SPARSE WITNESS CHECKS: PASS")
    print("PRIOR RULE COMPARISON: PASS (not an exhaustive literature search)")

if __name__ == "__main__":
    main()
