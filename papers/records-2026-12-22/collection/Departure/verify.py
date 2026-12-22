"""Extract all thirty-five chapters together. Run here with Python assertions enabled."""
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
for n,t in [('Departure',20)]:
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
os.environ['OMP_NUM_THREADS']='2'
for n in ('phase','memory','test','radial_check','motion','accuracy','spot')+(('opacity','standard') if '--camb' in sys.argv else ()):
    result=subprocess.check_output([sys.executable,'-B',n+'.py'],text=True,encoding='utf8',cwd=root)
    ref=(root/(n+'.txt')).read_text(encoding='utf8')
    if result!=ref:
        print('\n'.join(list(difflib.unified_diff(ref.splitlines(),result.splitlines()))[:12]))
        raise ValueError(n+' differs from archived output')
    print(n,len(result.splitlines()),'lines match',flush=True)
os.chdir(root)
from certificate import exact, score, y
assert 2.1378<float(exact())<2.1379 and abs(score(y)-float(exact()))<1e-10
if '--sky' in sys.argv or '--full' in sys.argv:
    subprocess.run([sys.executable,'-B','replay.py']+(['--full'] if '--full' in sys.argv else []),check=True)
from pathlib import Path
import numpy as np,json
t=np.loadtxt('horizon.txt').reshape(6,30,-1)
data=np.stack([np.loadtxt('sky_'+ch+'.txt')[2:32,1:3] for ch in ['TT','TE','EE']],axis=1)
std=np.loadtxt('standard.txt')[:,1:4]
m=np.loadtxt('motion.txt').reshape(7,8,7)[[0,1,2,3,4,6]]
c=np.loadtxt('../Imprint/plasma.txt',skiprows=12)
rows=t[:,0,0].astype(int).tolist()
spectra=np.concatenate([data.transpose(1,2,0),std.T[:,None],t[:,:,2:].transpose(2,0,1)],axis=1).tolist()
costs=np.vstack([m[0,:,1],m[:,:,4]/c[:,4]]).tolist()
src=(root/'index.html').read_text(encoding='utf8')
def compare(a,b):
    if isinstance(a,list):
        assert len(a)==len(b)
        return sum(compare(x,y) for x,y in zip(a,b))
    if isinstance(a,str):
        assert a==b
        return 0
    assert a==b or abs(a-b)<=1e-10*max(abs(a),abs(b),1e-95),(a,b)
    return 1
count=0
for name,ref in [('rows',rows),('spectra',spectra),('costs',costs)]:
    saved=json.loads(src.split('const '+name+'=')[1].split(';')[0])
    count+=compare(ref,saved)





assert len(rows)==6 and len(spectra)==3 and len(costs)==7
assert count==872
assert all(a[7]>0 for a in costs)
assert abs(costs[1][7]-.35820553)<1.e-7
assert all(abs(f-1)<.0012 for f in costs[-1])
print(count,'numbers verified in the interactive comparison.')
if '--previous' in sys.argv:
    print('Replaying thirty-four earlier editions.',flush=True)
    subprocess.run([sys.executable,'-B','verify.py','--previous']+(['--lean'] if '--lean' in sys.argv else []),
                   cwd=root.parent/'Imprint',check=True)
print('Replay complete.')
