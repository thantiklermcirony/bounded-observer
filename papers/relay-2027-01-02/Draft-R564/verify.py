"""Replay the R564 review. Run with assertions on. No network calls in Python checks."""
import subprocess as sp
from pathlib import Path
import sys,os,re,hashlib
base=Path(__file__).resolve().parent
if not __debug__:raise RuntimeError('Enable assertions')
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[key]='1'
os.environ['PYTHONUTF8']='1'
def main():
    root=base
    if not (root/'SHA256SUMS.txt').is_file(): raise RuntimeError('Manifest missing')
    if (root/'SHA256SUMS.txt').is_file():
        count=0
        for row in (root/'SHA256SUMS.txt').read_text(encoding='utf-8').splitlines():
            h,p=row.split('  ',1)
            assert hashlib.sha256((root/p).read_bytes()).hexdigest()==h, p
            count+=1
        print(root.name,'SHA-256 matched',count,'files',flush=True)
    if '--exact' not in sys.argv:
        prior=base.parent/'Draft-R560'
        assert hashlib.sha256((prior/'SHA256SUMS.txt').read_bytes()).hexdigest()=='6ca717ea8772b98b99524ad1a734fb98ba47c149ce96d1d3254e808797d89223'
        checked=0
        for row in (prior/'SHA256SUMS.txt').read_text(encoding='utf-8').splitlines():
            h,p=row.split('  ',1)
            if p.startswith('reference/') and p.endswith('.py'):
                assert hashlib.sha256((prior/p).read_bytes()).hexdigest()==h,p
                checked+=1
        print('R560 source hashes matched',checked,flush=True)
        helper=base.parent/'Draft-R563'
        for p,h in {'threshold.py': '02c39d350d5ab781040477b4e25a195248f6cf486cb0280844253b721454b547', 'station.py': '52f13ab50a4874e94ab6e9401d3a14a88424aa6d940e406e7bfa2038319a215d'}.items():assert hashlib.sha256((helper/p).read_bytes()).hexdigest()==h,p
        print('R563 reader and threshold sources matched',flush=True)
    exact=['places']
    numerical=['fourier']
    assert sorted(p.stem for p in base.glob('*.py') if p.name!='verify.py')==sorted(exact+numerical)
    jobs=exact if '--exact' in sys.argv else exact+numerical
    for f in jobs:
        p=base/(f+'.py')
        t=sp.run([sys.executable,'-B',p.name],cwd=p.parent,capture_output=True,text=True,encoding='utf8')
        if t.returncode or t.stderr:
            print(t.stdout,t.stderr);raise RuntimeError(f)
        match=t.stdout==p.with_suffix('.txt').read_text(encoding='utf-8')
        if f in exact or '--strict' in sys.argv:assert match,f
        print(f,'transcript matched' if match else 'completed, floating output differs',flush=True)
        if not match:print(t.stdout)
    if '--lean' in sys.argv:
        # Run from this directory under lake env of a matching Mathlib checkout.
        for name in ['Places']:
            p=base/(name+'.lean')
            t=sp.run(['lean','-j4','-DwarningAsError=true',str(p)],capture_output=True,text=True,encoding='utf-8')
            if t.returncode or t.stderr:
                print(t.stdout,t.stderr);raise RuntimeError(name)
            assert t.stdout==(base/(name+'-log.txt')).read_text(encoding='utf-8')
            assert 'sorryAx' not in t.stdout
            print(name,'Lean transcript matched',flush=True)
if __name__=='__main__':main()
