"""Extract all twenty-nine chapters together. Run here with Python assertions enabled."""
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
for n,t in [('Structure',52)]:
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
for n in ('transfer','resolved','tensor','clock','growth','split','twice','ruler'):
    result=subprocess.check_output([sys.executable,'-B',n+'.py'],text=True,encoding='utf8',cwd=root)
    ref=(root/(n+'.txt')).read_text(encoding='utf8')
    if result!=ref:
        print('\n'.join(list(difflib.unified_diff(ref.splitlines(),result.splitlines()))[:12]))
        raise ValueError(n+' differs from archived output')
    print(n,len(result.splitlines()),'lines match',flush=True)
import json,re
import transfer, growth, numpy as np
rows=transfer.rows()
z,rs,cov,joint,jcov=growth.load_sdss()
_,g,_=growth.predictions(z)
amp=growth.profile(rs,cov,g)[0]
amp3=growth.profile(rs[:3],cov[:3,:3],g[:3])[0]
flat=growth.profile(rs,cov,np.ones_like(rs))[0]
spectra=np.stack([z,rs,np.sqrt(np.diag(cov)),amp*g,amp3*g,np.full_like(g,flat)],axis=1).tolist()
costs=[[int(n),float(low),float(hi)] for n,low,hi in re.findall(r'^ *(\d+) \[([-\d.]+), ([-\d.]+)\]',(root/'tensor.txt').read_text().split('intersected with direct')[-1],re.M)]
src=(root/'index.html').read_text(encoding='utf8')
for name,ref,width in [('rows',rows,5),('spectra',spectra,6),('costs',costs,3)]:
    saved=json.loads(src.split('const '+name+'=')[1].split(';')[0])
    assert len(saved)==len(ref)
    for line,row in zip(saved,ref,strict=True):
        assert len(line)==width and all(abs(x-y)<=1e-11*abs(y)+1e-14 for x,y in zip(line,row,strict=True))
assert len(rows)==121 and len(spectra)==4 and len(costs)==7
assert rows[65][3]>.008 and rows[70][3]<-.008
assert costs[4][0]==190 and costs[4][1]>0>costs[5][2] and costs[5][0]==191
assert abs(g[-1]/g[0]-.808003)<1e-6
assert abs(amp3*g[-1]-.375657)<1e-6
sol=transfer.slow(0)
pf=sol(np.log(transfer.Y))[0]
for zi,gi in zip(z,g):
    y=1+zi
    p0,w0=sol(np.log(transfer.Y/y))
    assert abs(1.5*growth.omega(1/y)*w0/(y*pf)-gi)<1e-10
print('All 650 embedded numbers, two sign tests and growth comparison passed.')
if '--previous' in sys.argv:
    print('Replaying twenty-eight earlier editions.',flush=True)
    subprocess.run([sys.executable,'-B','verify.py','--previous']+(['--lean'] if '--lean' in sys.argv else []),
                   cwd=root.parent/'Return-Field',check=True)
print('Replay complete.')
