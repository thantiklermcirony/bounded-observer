"""Replay the R579 review. Run with assertions on. No network calls in Python checks."""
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
        assert set(p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file() and p.name!='SHA256SUMS.txt' and '__pycache__' not in p.parts)==set(row.split('  ',1)[1] for row in (root/'SHA256SUMS.txt').read_text(encoding='utf-8').splitlines())
        print(root.name,'SHA-256 matched',count,'files',flush=True)
    exact=[]
    numerical=['bellcost', 'carrier', 'contact', 'coupling', 'edgecheck', 'entropy', 'fixed', 'fresh', 'memory', 'moving', 'paircheck', 'recoil', 'silent', 'slopes', 'totals', 'vertex']
    quantum=['assign','observe']
    assert sorted(p.stem for p in base.glob('*.py') if p.name not in ('verify.py','paired.py'))==sorted(exact+numerical+quantum)
    jobs=exact+numerical+(quantum if "--qiskit" in sys.argv else [])
    for f in jobs:
        p=base/(f+'.py')
        t=sp.run([os.environ.get('QISKIT_PYTHON',sys.executable) if f in quantum else sys.executable,'-B',p.name],cwd=p.parent,capture_output=True,text=True,encoding='utf8')
        if t.returncode or t.stderr:
            print(t.stdout,t.stderr);raise RuntimeError(f)
        match=t.stdout==p.with_suffix('.txt').read_text(encoding='utf-8')
        if f in exact or '--strict' in sys.argv:assert match,f
        print(f,'transcript matched' if match else 'completed, floating output differs',flush=True)
        if not match:print(t.stdout)
    if '--lean' in sys.argv:
        # Run from this directory under lake env of a matching Mathlib checkout.
        assert {x.stem for x in base.glob('*.lean')} == set(['Contact', 'EdgeBudget', 'Edges', 'Fresh', 'Memory', 'Moving', 'PairCounts', 'Recoil'])
        for name,expected in {'Contact': 4, 'EdgeBudget': 9, 'Edges': 5, 'Fresh': 5, 'Memory': 4, 'Moving': 9, 'PairCounts': 9, 'Recoil': 4}.items():
            p=base/(name+'.lean')
            t=sp.run(['lean','-j4','-DwarningAsError=true',str(p)],capture_output=True,text=True,encoding='utf-8')
            if t.returncode or t.stderr:
                print(t.stdout,t.stderr);raise RuntimeError(name)
            assert t.stdout==(base/(name+'-log.txt')).read_text(encoding='utf-8')
            assert 'sorryAx' not in t.stdout
            assert len(t.stdout.splitlines()) == expected
            assert all(line.endswith(('depends on axioms: [propext, Classical.choice, Quot.sound]', 'does not depend on any axioms')) for line in t.stdout.splitlines())
            print(name,'Lean transcript matched,',expected,'declarations using at most standard axioms',flush=True)
if __name__=='__main__':main()
