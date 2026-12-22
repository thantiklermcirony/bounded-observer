"""Extract all thirty-two chapters together. Run here with Python assertions enabled."""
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
for n,t in [('Selection',41)]:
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
for n in ('attractor','slip','shell','gap','marks','multipoles','contrast','vacuum'):
    result=subprocess.check_output([sys.executable,'-B',n+'.py'],text=True,encoding='utf8',cwd=root)
    ref=(root/(n+'.txt')).read_text(encoding='utf8')
    if result!=ref:
        print('\n'.join(list(difflib.unified_diff(ref.splitlines(),result.splitlines()))[:12]))
        raise ValueError(n+' differs from archived output')
    print(n,len(result.splitlines()),'lines match',flush=True)
from pathlib import Path
import json, numpy as np, slip, marks, gap, contrast
red=[.01,.10,.20,.30,.38,.51,.61,.75,1.,1.5,2.,3.,4.]
rows=[[z,*slip.motion(1+z)[-2:],slip.calibrated(1+z)[3]] for z in red]
spectra=[gap.table(),contrast.table()]
costs=marks.table()
src=(root/'index.html').read_text(encoding='utf8')
def compare(a,b):
    if isinstance(a,list):
        assert len(a)==len(b)
        return sum(compare(x,y) for x,y in zip(a,b))
    if isinstance(a,str):
        assert a==b
        return 0
    assert a==b or abs(a-b)<=1e-10*max(abs(a),abs(b),1e-16),(a,b)
    return 1
count=0
for name,ref in [('rows',rows),('spectra',spectra),('costs',costs)]:
    saved=json.loads(src.split('const '+name+'=')[1].split(';')[0])
    count+=compare(ref,saved)


assert len(rows)==13 and len(spectra[0])==240 and len(spectra[1])==12 and len(costs)==20
assert all(l-1e-13<=v<=h+1e-13 for _,_,_,_,v,l,h in spectra[0])
assert all(e[9]>e[6]>e[5] for e in spectra[1])
assert costs[0][4]>0 and costs[14][4]<0
assert abs(rows[4][1]-rows[4][3])<1e-10
print(count,'numbers verified in the interactive comparison.')
if '--previous' in sys.argv:
    print('Replaying thirty-one earlier editions.',flush=True)
    subprocess.run([sys.executable,'-B','verify.py','--previous']+(['--lean'] if '--lean' in sys.argv else []),
                   cwd=root.parent/'Lightcone',check=True)
print('Replay complete.')
