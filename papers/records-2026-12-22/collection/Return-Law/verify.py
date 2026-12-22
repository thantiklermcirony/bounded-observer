"""Extract all twenty-five chapters together. Run here with Python assertions enabled."""
from pathlib import Path
import hashlib,difflib,os,re,sys,subprocess
root=Path(__file__).resolve().parent
if not __debug__: raise RuntimeError('Run without optimization.')
os.environ.update(PYTHONUTF8='1',OPENBLAS_NUM_THREADS='2')
manifest=root/'SHA256SUMS.txt'
if manifest.is_file():
    files=manifest.read_text(encoding='utf8').splitlines()
    for row in files:
        h,f=row.split('  ')
        assert hashlib.sha256((root.parent/f).read_bytes()).hexdigest()==h,f
    print(len(files),'checksums match',flush=True)
for p in root.iterdir():
    if p.suffix not in {'.md','.html'}:continue
    for pair in re.findall(r'\]\(([^)]+)\)|href="([^"]+)"',p.read_text(encoding='utf8')):
        a=pair[0] or pair[1]
        if not a.startswith(('https://','#')): assert (root/a.split('#')[0]).is_file(),(p,a)
print('Local link targets exist.')
for n,t in [('ReturnLaw',40)]:
    src=(root/(n+'.lean')).read_text(encoding='utf8')
    assert not re.search(r'\bsorry\b|\badmit\b|\baxiom\b',src)
    logs=(root/(n+'-log.txt')).read_text(encoding='utf8')
    if '--lean' in sys.argv:
        out=subprocess.run(['lean','-j3','-DwarningAsError=true',n+'.lean'],cwd=root,capture_output=True,text=True)
        if out.returncode or out.stderr:raise RuntimeError(out.stdout+out.stderr)
        assert out.stdout.splitlines()==logs.splitlines()
    assert len(logs.splitlines())==src.count('#print axioms')==t
    assert all(l.endswith(('does not depend on any axioms','depends on axioms: [propext]','depends on axioms: [propext, Classical.choice, Quot.sound]')) for l in logs.splitlines())
    print(n,t,'recompiled' if '--lean' in sys.argv else 'saved entries',flush=True)
for n in ('geometry','returnlaw','cost','bothways','handed','fluctuations','meter'):
    result=subprocess.check_output([sys.executable,'-B',n+'.py'],text=True,encoding='utf8',cwd=root)
    ref=(root/(n+'.txt')).read_text(encoding='utf8')
    if result!=ref:
        print('\n'.join(list(difflib.unified_diff(ref.splitlines(),result.splitlines()))[:12]))
        raise ValueError(n+' differs from archived output')
    print(n,len(result.splitlines()),'lines match',flush=True)
import math, json, returnlaw, cost
from pathlib import Path
pi=math.pi
stop=pi*math.sqrt(5)
steps=sorted(set([j/100 for j in range(1,704)]+[math.log(t) for t in [1.1,1.5,2,5]]+[pi,2*pi,stop]))
rows=[cost.cases(s)+[min(90.,(math.hypot(pi,s/2)-pi)*180/pi)] for s in steps]
spectra=[[m,2*m*returnlaw.step(m),math.exp(2*m*returnlaw.step(m))] for m in range(4,101)]

src=(root/'index.html').read_text(encoding='utf8')
for name,ref,width in [('rows',rows,6),('spectra',spectra,3)]:
    saved=json.loads(src.split('const '+name+'=')[1].split(';')[0])
    assert len(saved)==len(ref)
    for line,row in zip(saved,ref,strict=True):
        assert len(line)==width and all(abs(x-y)<=1e-12*abs(y)+1e-15 for x,y in zip(line,row,strict=True))
assert len(rows)==710 and len(spectra)==97
assert all(r[2]>=r[3]>=0 and 90>=r[5]>=0 for r in rows)
assert all(a[2]>b[2]>math.exp(stop) for a,b in zip(spectra,spectra[1:]))
assert abs(next(r[4] for r in rows if r[1]==2.0))<1e-13
assert abs(next(r[5] for r in rows if r[0]==2*pi)-74.56)<.005
finite=float(next(row.split()[1] for row in (root/'cost.txt').read_text(encoding='utf8').splitlines() if row.startswith('1.00  ')))
assert finite<.426 and .5-finite>.06
assert f'{finite:.3f}' in src and f'{.5-finite:.3f}' in src
print('All 4551 embedded table values and finite comparison passed.')
if '--previous' in sys.argv:
    print('Replaying twenty-four earlier editions.',flush=True)
    subprocess.run([sys.executable,'-B','verify.py','--previous']+(['--lean'] if '--lean' in sys.argv else []),
                   cwd=root.parent/'Area-Detector',check=True)
print('Replay complete.')
