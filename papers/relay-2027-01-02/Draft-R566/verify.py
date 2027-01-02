"""Replay the R566 review. Run with assertions on. No network calls in Python checks."""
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
    exact=['interval','paircheck','inertia','verdict','score']
    numerical=['wall','pole','curvature','gauge','vecwall','fluctuate','fock','window',
               'normal','packets','meter','boost','shell']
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
    def digests(f,tag='integers'):
        return sorted(re.findall(re.escape(tag)+r' ([a-f0-9]{64})',(base/f).read_text(encoding='utf-8')))
    for tag,f in [('b=.5 column','../Draft-R565/certificate.txt'),('b=.75 scaled column','paircheck.txt')]:
        assert len(digests(f))==3 and digests('interval.txt',tag)==digests(f)
        print(tag,'all three paired numerators matched by SHA-256',flush=True)
    if '--lean' in sys.argv:
        # Run from this directory under lake env of a matching Mathlib checkout.
        for name in ['Wall']:
            p=base/(name+'.lean')
            t=sp.run(['lean','-j4','-DwarningAsError=true',str(p)],capture_output=True,text=True,encoding='utf-8')
            if t.returncode or t.stderr:
                print(t.stdout,t.stderr);raise RuntimeError(name)
            assert t.stdout==(base/(name+'-log.txt')).read_text(encoding='utf-8')
            assert 'sorryAx' not in t.stdout
            print(name,'Lean transcript matched',flush=True)
if __name__=='__main__':main()
