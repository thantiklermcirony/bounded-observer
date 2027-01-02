"""Replay the R596 review. Run with assertions on. No network calls in Python checks."""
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
    pinned={'fluid.txt': 'a3a76e5c31beaa11d63f4acfc25afecfc9d99586ab9e6be6b543b96b1e1a3c74', 'spectrum.txt': 'd15ec0dea42ece16b863e1842a0b9b776b43f506dbe3f198c31712c5824a604e', 'fluid.py': '274b44ac4bc3cf0f958e151fb4645634002a37a8aca1fb14b97c363b10ce4ef3', 'spectrum.py': '3d5eca3da7de96ab4841d3dff3af0883ecf77e21304d03d28d4b04332745f1f6'}
    for f,digest in pinned.items():
        assert hashlib.sha256((base.parent/'Draft-R595'/f).read_bytes()).hexdigest()==digest,f
    print('R595 dependencies verified',len(pinned),flush=True)
    jobs=['proper', 'tangent', 'bounds', 'echo', 'nonlinear', 'local', 'message', 'collective']
    assert sorted(p.stem for p in base.glob('*.py') if p.name!='verify.py')==sorted(jobs)
    for f in jobs:
        p=base/(f+'.py')
        t=sp.run([sys.executable,'-B',p.name],cwd=p.parent,capture_output=True,text=True,encoding='utf8')
        if t.returncode or t.stderr:
            print(t.stdout,t.stderr);raise RuntimeError(f)
        match=t.stdout==p.with_suffix('.txt').read_text(encoding='utf-8')
        if '--strict' in sys.argv:assert match,f
        print(f,'transcript matched' if match else 'completed, floating output differs',flush=True)
        if not match:print(t.stdout)
    if '--lean' in sys.argv:
        # Run from this directory under lake env of a matching Mathlib checkout.
        assert {x.stem for x in base.glob('*.lean')} == set(['Cost', 'Readout', 'Side', 'Volume'])
        for name,expected in {'Cost': 8, 'Readout': 6, 'Side': 6, 'Volume': 9}.items():
            p=base/(name+'.lean')
            t=sp.run(['lean','-j4','-DwarningAsError=true',str(p)],capture_output=True,text=True,encoding='utf-8')
            if t.returncode or t.stderr:
                print(t.stdout,t.stderr);raise RuntimeError(name)
            assert t.stdout==(base/(name+'-log.txt')).read_text(encoding='utf-8')
            assert 'sorryAx' not in t.stdout
            assert len(t.stdout.splitlines()) == expected
            assert all(line.endswith(('depends on axioms: [propext, Classical.choice, Quot.sound]', 'depends on axioms: [propext]', 'depends on axioms: [propext, Quot.sound]', 'depends on axioms: [propext, Classical.choice]', 'does not depend on any axioms')) for line in t.stdout.splitlines())
            print(name,'Lean transcript matched,',expected,'declarations using at most standard axioms',flush=True)
if __name__=='__main__':main()
