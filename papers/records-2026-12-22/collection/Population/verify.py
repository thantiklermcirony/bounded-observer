"""Extract all thirty chapters together. Run here with Python assertions enabled."""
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
for n,t in [('Population',32)]:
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
for n in ('observer','spectrum','pair','survey','cost','floor','uniform','shell','patterns'):
    result=subprocess.check_output([sys.executable,'-B',n+'.py'],text=True,encoding='utf8',cwd=root)
    ref=(root/(n+'.txt')).read_text(encoding='utf8')
    if result!=ref:
        print('\n'.join(list(difflib.unified_diff(ref.splitlines(),result.splitlines()))[:12]))
        raise ValueError(n+' differs from archived output')
    print(n,len(result.splitlines()),'lines match',flush=True)
import json
import patterns, pair, survey, observer
import numpy as np
n=pair.modes(70)
x,df,z,p=pair.reference(n,(1060,1.61,1.51,1.38,1),.003,2e-10)
ps=patterns.spectra(n)[[4,5,6,7,8,9,2]]
d=np.arange(0,1.601,.002)
out=pair.corr(n,d,[pair.gram(x,df,z,p,1)],ps)[0]
rows=[]
for v in out:
    e=[round(t[0],3) for t in patterns.features(v,d)]
    rows.append([e,np.round(v[325:701]/v[0]*1000,8).tolist()])
spectra=[]
for red,_,_,s,y,V in survey.load():
    grid,b=patterns.bins(s,red,4)
    c=pair.corr(n,np.r_[0,grid],[pair.gram(x,df,z,p,1+red)],ps)[0]
    lines=[]
    for v in c:
        h=(v[1:].reshape(b.shape)*b).sum(axis=1)/v[0]
        amp,base,chisq=patterns.fit(s,y,V,h)
        U=np.linalg.cholesky(V)
        B=np.column_stack([((s-100)/50)**j for j in range(4)])
        coeff=np.linalg.lstsq(np.linalg.solve(U,B),np.linalg.solve(U,y-amp*h),rcond=None)[0]
        pred=B@coeff+amp*h
        assert abs((y-pred)@np.linalg.solve(V,y-pred)-chisq)<1e-6
        lines.append([round(chisq,6),np.round(1000*pred,7).tolist()])
    spectra.append([red,s.tolist(),np.round(1000*y,7).tolist(),np.round(1000*np.sqrt(V.diagonal()),7).tolist(),lines])
costs=[[u,observer.count(u)] for u in (2,21,63,100,500,1000,5000,10000,20000,47430)]
src=(root/'index.html').read_text(encoding='utf8')
def compare(a,b):
    if isinstance(a,list):
        assert len(a)==len(b)
        return sum(compare(x,y) for x,y in zip(a,b))
    assert abs(a-b)<1.e-6,(a,b)
    return 1
count=0
for name,ref in [('rows',rows),('spectra',spectra),('costs',costs)]:
    saved=json.loads(src.split('const '+name+'=')[1].split(';')[0])
    count+=compare(ref,saved)
assert len(rows)==7 and len(spectra)==3 and len(costs)==10
assert rows[0][0][2]==.992 and rows[-1][0]==[]
assert costs[2]==[63,739]
assert all(r[0]>36 for s in spectra for r in s[-1])
print(count,'chart numbers, disjoint alternative count and all displayed fits passed.')
if '--previous' in sys.argv:
    print('Replaying twenty-nine earlier editions.',flush=True)
    subprocess.run([sys.executable,'-B','verify.py','--previous']+(['--lean'] if '--lean' in sys.argv else []),
                   cwd=root.parent/'Structure',check=True)
print('Replay complete.')
