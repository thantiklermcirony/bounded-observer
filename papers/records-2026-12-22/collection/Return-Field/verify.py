"""Extract all twenty-eight chapters together. Run here with Python assertions enabled."""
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
for n,t in [('ReturnField',51)]:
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
for n in ('compose','metric','rotor','sky','repair','clock','matter','weak'):
    result=subprocess.check_output([sys.executable,'-B',n+'.py'],text=True,encoding='utf8',cwd=root)
    ref=(root/(n+'.txt')).read_text(encoding='utf8')
    if result!=ref:
        print('\n'.join(list(difflib.unified_diff(ref.splitlines(),result.splitlines()))[:12]))
        raise ValueError(n+' differs from archived output')
    print(n,len(result.splitlines()),'lines match',flush=True)
from pathlib import Path
from pathlib import Path
import json,sky,repair
from fractions import Fraction as F
rows=sky.plotrows()
p=sky.trial(repair.example)
for i,r in enumerate(rows):r[-1]=p[sky.ii[i]]
spectra=[[j/100,*map(float,sky.bounds(F(j,100)))] for j in range(426)]
t,x,b=repair.slow(1)
costs=[[a,c,d] for a,c,d in zip(t[::2],x[::2],b[::2])]

src=(root/'index.html').read_text(encoding='utf8')
for name,ref,width in [('rows',rows,5),('spectra',spectra,4),('costs',costs,3)]:
    saved=json.loads(src.split('const '+name+'=')[1].split(';')[0])
    assert len(saved)==len(ref)
    for line,row in zip(saved,ref,strict=True):
        assert len(line)==width and all(abs(x-y)<=1e-11*abs(y)+1e-14 for x,y in zip(line,row,strict=True))
assert len(rows)==6 and len(spectra)==426 and len(costs)==501
assert all(a[1]>b[1] and a[2]>b[2]>0 for a,b in zip(spectra,spectra[1:]))
assert spectra[401][1]>1e-12>spectra[402][1]
assert max(abs(row[2]-1) for row in costs)<.0007
assert abs(max(abs((sky.trial(sky.geom)-sky.data)/sky.np.sqrt(sky.v.diagonal())))-1.51)<.005
assert abs(max(abs((p-sky.data)/sky.np.sqrt(sky.v.diagonal())))-1.97)<.005
print('All 3237 embedded values and model comparisons passed.')
if '--previous' in sys.argv:
    print('Replaying twenty-seven earlier editions.',flush=True)
    subprocess.run([sys.executable,'-B','verify.py','--previous']+(['--lean'] if '--lean' in sys.argv else []),
                   cwd=root.parent/'Quantum-Write',check=True)
print('Replay complete.')
