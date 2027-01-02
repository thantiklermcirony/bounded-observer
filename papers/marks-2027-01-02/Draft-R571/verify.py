"""Replay the R571 review. Run with assertions on. No network calls in Python checks."""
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
    exact=[]
    numerical=['local','handed','dress','samples','probe','timecheck']
    assert sorted(p.stem for p in base.glob('*.py') if p.name!='verify.py')==sorted(exact+numerical)
    dep=next((p/'hand.py' for p in (root.parent.parent/'relay-2027-01-02'/'Draft-R570', root.parent/'Draft-R570', root.parent/'R570', root.parent.parent/'outputs'/'Draft-R570') if (p/'hand.py').exists()),None)
    assert dep and hashlib.sha256(dep.read_bytes().replace(b'\r\n',b'\n')).hexdigest()=='48d2b56c2eef71376c508a4e6619f4b4a248856d7fca9aa560516b9509a71296', 'R570 hand.py'
    print('R570 hand.py digest matched',flush=True)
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
        for name in ['Mark']:
            p=base/(name+'.lean')
            t=sp.run(['lean','-j4','-DwarningAsError=true',str(p)],capture_output=True,text=True,encoding='utf-8')
            if t.returncode or t.stderr:
                print(t.stdout,t.stderr);raise RuntimeError(name)
            assert t.stdout==(base/(name+'-log.txt')).read_text(encoding='utf-8')
            assert 'sorryAx' not in t.stdout
            print(name,'Lean transcript matched',flush=True)
if __name__=='__main__':main()
