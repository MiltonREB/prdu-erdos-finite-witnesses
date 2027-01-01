#!/usr/bin/env python3
"""Check original Colab archive, exact generated Lean sources and logged declarations.
This script reads evidence; it does not run Lean. To replay use replay_lean.py.
"""
from collections import Counter
from pathlib import Path, PurePosixPath
import hashlib, itertools, json, re, zipfile
from verify import verify_record, require

ROOT = Path(__file__).resolve().parent
ARCHIVE = ROOT / 'lean/colab_original.zip'
ARCHIVE_HASH = 'e4ed6a4dde4b92f50d7a533dfaee81ae0c44497fcc7f2feebc795d42c7ead8cf'
CORE_HASH = '9c9ef4a26ea38ef235ae419012fe02ddd8c65763b87bea7003d7792649d6e488'
DATA_HASH = 'e58c1d647ff4497ece970759acb6f3c2204bab4935a870a03eabc06d9c8ca793'
NEGATIVE_HASH = 'c3ece005a19f7ccc8aa6ded17b130be42fb942ed4535ebe6599ca3cb2eff8ca3'
VERSION = 'Lean (version 4.19.0, x86_64-unknown-linux-gnu, commit 6caaee842e94, Release)'
sha = lambda x: hashlib.sha256(x).hexdigest()

def source(batch, mode, core):
    parts=[core,'namespace PRDU_MO\n']
    tactic='native_decide' if mode=='native' else 'decide +kernel'
    for r in batch:
        n,t,e,p,k,m=[r[x] for x in ('n','lower','upper','penalty','peaks','mass')]
        name=f'N{n:03}'
        bits=', '.join('true' if c=='+' else 'false' for c in r['sequence'])
        parts += [f'-- SHA256 of the original sign word plus LF: {r["sha256_lf"]}',
                  f'def word{name} : List Bool := [{bits}]',
                  f'theorem metrics{name} : measure word{name} {t} = ⟨{2*n}, {n}, {n}, {m}, {e}, {p}, {k}, 0⟩ := by\n  {tactic}',
                  f'theorem witness{name} : HasWitness {n} {e} :=\n  ⟨word{name}, {t}, {p}, {k}, metrics{name}⟩',
                  f'#print axioms metrics{name}',f'#print axioms witness{name}']
        if e==t:
            parts += [f'theorem optimal{name}_conditional (lb : UniformLowerBound) : Optimal {n} {e} := by\n  constructor\n  · exact witness{name}\n  · intro m hm\n    have h := lb {n} m hm\n    omega',
                      f'#print axioms optimal{name}_conditional']
        parts += [f'#eval "PASS N={n} E={e} P={p}"','']
    parts += ['end PRDU_MO','']
    return '\n'.join(parts).encode()

def check_log(log, batch, mode):
    lines=log.decode().splitlines()
    # These are the exact 4.19.0 axiom reports emitted by the original source.
    a='does not depend on any axioms' if mode=='kernel' else 'depends on axioms: [Lean.ofReduceBool]'
    o='depends on axioms: [propext, Quot.sound]' if mode=='kernel' else 'depends on axioms: [propext, Lean.ofReduceBool, Quot.sound]'
    expected=[]
    for r in batch:
        name=f'N{r["n"]:03}'
        expected += [f"'PRDU_MO.metrics{name}' {a}",f"'PRDU_MO.witness{name}' {a}"]
        if r['lower']==r['upper']:
            expected += [f"'PRDU_MO.optimal{name}_conditional' {o}"]
        expected += [f'"PASS N={r["n"]} E={r["upper"]} P={r["penalty"]}"']
    require(lines==expected, f'{mode} log contents differ, N={batch[0]["n"]}')

def audit():
    require(sha(ARCHIVE.read_bytes())==ARCHIVE_HASH,'original ZIP sha256')
    with zipfile.ZipFile(ARCHIVE) as z:
        names=z.namelist()
        require(len(names)==len(set(names)) and all(not PurePosixPath(n).is_absolute() and '..' not in PurePosixPath(n).parts for n in names),'archive paths')
        files={n:z.read(n) for n in names}
    mf={}
    for line in files['SHA256SUMS'].decode().splitlines():
        digest,path=line.split('  ',1)
        require(path not in mf,'duplicate hash path')
        mf[path]=digest
    require(set(mf)==set(files)-{'SHA256SUMS'} and len(mf)==84,'manifest coverage')
    require(all(sha(files[p])==h for p,h in mf.items()),'manifest hashes')
    raw=(ROOT/'data/witnesses.jsonl').read_bytes()
    require(sha(raw)==DATA_HASH and raw==files['witnesses.jsonl'],'frozen words')
    require(sha(files['Core.lean'])==CORE_HASH and sha(files['NegativeControls.lean'])==NEGATIVE_HASH,'core or control source hash')
    require(files['lean_version.txt'].decode().strip()==VERSION,'Lean version')
    rows=list(map(json.loads,raw.splitlines()))
    require(len(rows)==108,'dataset coverage')
    for n,r in enumerate(rows,1): verify_record(r,n)
    core=files['Core.lean'].decode()
    modes={}
    for mode,size in [('native',12),('kernel',4)]:
        summary=json.loads(files[f'{mode}_summary.json'])
        require(summary['status']=='PASS' and summary['version']==VERSION and summary['checked']==list(range(1,109)),'summary status')
        groups=[rows[i:i+size] for i in range(0,108,size)]
        require(len(summary['results'])==len(groups),'batch coverage')
        for b,batch in zip(summary['results'],groups):
            ns=[r['n'] for r in batch]
            label=f'N{ns[0]:03}_N{ns[-1]:03}'
            p=f'{mode}/{label}'
            require(b['status']=='PASS' and b['mode']==mode and b['batch']==label and b['dimensions']==ns,'batch identity')
            require(sha(files[p+'.lean'])==b['source_sha256'] and sha(files[p+'.log'])==b['log_sha256'],'batch hashes')
            require(files[p+'.lean']==source(batch,mode,core),'generated source differs')
            check_log(files[p+'.log'],batch,mode)
            require(b['lean_seconds']>0,'time')
        require(files[f'{mode}/smoke.lean']==source(rows[:3],mode,core),'smoke source')
        check_log(files[f'{mode}/smoke.log'],rows[:3],mode)
        modes[mode]={'witnesses':108,'metrics':108,'conditional_optimality':sum(r['lower']==r['upper'] for r in rows),'batches':len(groups),'recorded_seconds':sum(b['lean_seconds'] for b in summary['results'])}
        require(modes[mode]['conditional_optimality']==44,'conditional count')
    report={'archive_sha256':ARCHIVE_HASH,'dataset_sha256':DATA_HASH,'manifest_matches':84,'lean_version':VERSION,'independent_integer_checks':108,'modes':modes,
            'kernel_metrics_axioms':[],'kernel_witness_axioms':[],'kernel_conditional_axioms':['propext','Quot.sound'],
            'negative_control_source_present':True,'negative_control_original_log_present':False,
            'scope':'Archived source, exact log and hash consistency. No new Lean execution; external lower-bound theorem not imported.'}
    return files,rows,report

if __name__=='__main__':
    _,_,report=audit()
    print(json.dumps(report,indent=2))
    print('ARCHIVED LEAN EVIDENCE AUDIT: PASS')
