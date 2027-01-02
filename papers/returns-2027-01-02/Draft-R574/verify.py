"""Replay the R574 review. Run with assertions on. No network calls in Python checks."""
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
    exact=['returns','localtime','shape','sharp','memory','stopping']
    numerical=['monitor','mesh','quantum']
    assert sorted(p.stem for p in base.glob('*.py') if p.name not in ('verify.py','tables572.py','conformal.py'))==sorted(exact+numerical)
    jobs=exact+numerical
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
        for name in ['Returns']:
            p=base/(name+'.lean')
            t=sp.run(['lean','-j4','-DwarningAsError=true',str(p)],capture_output=True,text=True,encoding='utf-8')
            if t.returncode or t.stderr:
                print(t.stdout,t.stderr);raise RuntimeError(name)
            assert t.stdout==(base/(name+'-log.txt')).read_text(encoding='utf-8')
            assert 'sorryAx' not in t.stdout
            assert t.stdout.count('depends on axioms') == 22
            assert all(line.endswith('[propext, Classical.choice, Quot.sound]') for line in t.stdout.splitlines())
            print(name,'Lean transcript matched, 22 declarations with standard axioms',flush=True)
if __name__=='__main__':main()
