#!/usr/bin/env python3
"""Replay exact archived Lean batches using installed Lean 4.19.0.
No network operations or installation. Output must be a new directory.
"""
from pathlib import Path
import argparse, hashlib, json, subprocess, time
from verify_lean_evidence import audit, check_log, VERSION
from verify import require

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--mode',choices=['kernel','native','both'],default='kernel')
    ap.add_argument('--out',type=Path,required=True)
    ap.add_argument('--lean',default='lean',help='path to Lean executable (use the pinned toolchain)')
    a=ap.parse_args()
    files,rows,_=audit()
    ver=subprocess.check_output([a.lean,'--version'],text=True).strip()
    require('version 4.19.0,' in ver and 'commit 6caaee842e94' in ver,'Lean toolchain mismatch: '+ver)
    a.out.mkdir(parents=True,exist_ok=False)
    (a.out/'lean_version.txt').write_text(ver+'\n')
    def run(name,check):
        src=a.out/name
        src.parent.mkdir(parents=True,exist_ok=True)
        src.write_bytes(files[name])
        log=src.with_suffix('.log')
        start=time.monotonic()
        with log.open('wb') as f:
            result=subprocess.run([a.lean,str(src.resolve())],stdout=f,stderr=subprocess.STDOUT)
        require(result.returncode==0,f'Lean failed: {log}')
        check(log.read_bytes())
        sec=time.monotonic()-start
        print(f'{name}: PASS ({sec:.3f}s)',flush=True)
        return {'source':name,'seconds':sec,'status':'PASS'}
    def check_negative(b):
        text=b.decode()
        require('NEGATIVE CONTROLS: PASS' in text and 'sorryAx' not in text and 'error:' not in text,'negative controls')
    records=[run('NegativeControls.lean',check_negative)]
    for mode in (['kernel','native'] if a.mode=='both' else [a.mode]):
        size=4 if mode=='kernel' else 12
        for i in range(0,108,size):
            batch=rows[i:i+size]
            label=f'N{batch[0]["n"]:03}_N{batch[-1]["n"]:03}'
            records.append(run(f'{mode}/{label}.lean',lambda b:check_log(b,batch,mode)))
    (a.out/'replay_summary.json').write_text(json.dumps({'version':ver,'mode':a.mode,'records':records,'status':'PASS'},indent=2)+'\n')
    manifest=''.join(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(a.out)}\n' for p in sorted(a.out.rglob('*')) if p.is_file())
    (a.out/'SHA256SUMS').write_text(manifest)
    print('LEAN REPLAY: PASS')
if __name__=='__main__':main()
