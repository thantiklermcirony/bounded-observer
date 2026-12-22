"""Extract all twenty-six chapters together. Run here with Python assertions enabled."""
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
for n,t in [('LocalRecord',40)]:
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
for n in ('gravity','relay','drift','aperture','lift'):
    result=subprocess.check_output([sys.executable,'-B',n+'.py'],text=True,encoding='utf8',cwd=root)
    ref=(root/(n+'.txt')).read_text(encoding='utf8')
    if result!=ref:
        print('\n'.join(list(difflib.unified_diff(ref.splitlines(),result.splitlines()))[:12]))
        raise ValueError(n+' differs from archived output')
    print(n,len(result.splitlines()),'lines match',flush=True)
import math, json, gravity, aperture
from pathlib import Path
rows=[gravity.ratios(j/100) for j in range(101)]
spectra=[aperture.row((i/50)**2) for i in range(251)]
costs=[[j/100,*aperture.cost(100,j/100),*aperture.cost(1000,j/100)] for j in range(50,351)]

src=(root/'index.html').read_text(encoding='utf8')
for name,ref,width in [('rows',rows,4),('spectra',spectra,3),('costs',costs,7)]:
    saved=json.loads(src.split('const '+name+'=')[1].split(';')[0])
    assert len(saved)==len(ref)
    for line,row in zip(saved,ref,strict=True):
        assert len(line)==width and all(abs(x-y)<=1e-12*abs(y)+1e-15 for x,y in zip(line,row,strict=True))
assert len(rows)==101 and len(spectra)==251 and len(costs)==301
assert rows[0][3]-.006>1.0985>rows[-1][3]+.006
assert all(.0134<100*(a[-1]-b[-1])<.026 for a,b in zip(rows,rows[1:]))
assert all(.5<r[2]<=r[1]<1 for r in spectra)
assert all(a[1]>b[1] for a,b in zip(spectra,spectra[1:]))
assert all(r[2]>r[3] and r[5]>r[6] and abs(r[5]/r[2]-10**(r[0]-2))<1e-11 for r in costs)
print('All 3264 embedded values and model comparisons passed.')
if '--previous' in sys.argv:
    print('Replaying twenty-five earlier editions.',flush=True)
    subprocess.run([sys.executable,'-B','verify.py','--previous']+(['--lean'] if '--lean' in sys.argv else []),
                   cwd=root.parent/'Return-Law',check=True)
print('Replay complete.')
