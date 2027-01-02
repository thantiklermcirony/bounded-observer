"""Replay the R560 review. Run with assertions on. No network calls in Python checks."""
import subprocess as sp
from pathlib import Path
import sys,os,re,hashlib
base=Path(__file__).resolve().parent
if not __debug__:raise RuntimeError('Enable assertions')
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[key]='1'
os.environ['PYTHONUTF8']='1'
def main():
    if (base/'SHA256SUMS.txt').is_file():
        count=0
        for row in (base/'SHA256SUMS.txt').read_text(encoding='utf-8').splitlines():
            h,p=row.split('  ',1)
            assert hashlib.sha256((base/p).read_bytes()).hexdigest()==h, p
            count+=1
        print('SHA-256 matched',count,'files',flush=True)
    exact=['axis','bound','cost','words','geometry/witness','tally/check','audit-claims/probe']
    numerical=['resolution','microscopic','spectrum','joint','second/second','resample','reference/check_stack']
    jobs=exact if '--exact' in sys.argv else exact+numerical
    for f in jobs:
        p=base/(f+'.py')
        t=sp.run([sys.executable,'-B',p.name],cwd=p.parent,capture_output=True,text=True,encoding='utf8')
        if t.returncode or t.stderr:
            print(t.stdout,t.stderr);raise RuntimeError(f)
        match=t.stdout==p.with_suffix('.txt').read_text(encoding='utf-8')
        if f in exact or '--strict' in sys.argv:assert match,f
        if f=='reference/check_stack':assert '23 PASS, 0 FAIL' in t.stdout
        if f=='resample':assert t.stdout.count('after warmup')==2
        print(f,'transcript matched' if match else 'completed, floating output differs',flush=True)
        if not match:print(t.stdout)
    if '--lean' in sys.argv:
        # Run from this directory under lake env of a matching Mathlib checkout.
        for name in ['Five','ReturnGrid','tally/TallyCost']:
            p=base/(name+'.lean')
            t=sp.run(['lean','-j4','-DwarningAsError=true',str(p)],capture_output=True,text=True,encoding='utf-8')
            if t.returncode or t.stderr:
                print(t.stdout,t.stderr);raise RuntimeError(name)
            assert t.stdout==(base/(name+'-log.txt')).read_text(encoding='utf-8')
            assert 'sorryAx' not in t.stdout
            print(name,'Lean transcript matched',flush=True)
if __name__=='__main__':main()
