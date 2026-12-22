"""Extract all thirty-six chapters together. Run here with Python assertions enabled."""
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
for n,t in [('Flow',21),('Interpolate',17)]:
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
files_to_test=('counterflow','flux','history','survey','bias','summary','contrast','ratio')
if '--camb' in sys.argv:files_to_test+=('control','lenscontrol')
if '--full' in sys.argv:files_to_test+=('lensing','audit')
for n in files_to_test:
    result=subprocess.check_output([sys.executable,'-B',n+'.py'],text=True,encoding='utf8',cwd=root)
    ref=(root/(n+'.txt')).read_text(encoding='utf8')
    if result!=ref:
        print('\n'.join(list(difflib.unified_diff(ref.splitlines(),result.splitlines()))[:12]))
        raise ValueError(n+' differs from archived output')
    print(n,len(result.splitlines()),'lines match',flush=True)
os.chdir(root)
if '--sky' in sys.argv or '--full' in sys.argv:
    subprocess.run([sys.executable,'-B','replay.py'],check=True)
from pathlib import Path
import numpy as np,json
raw=np.loadtxt('contrast.txt',skiprows=2)
pick=[0,1,4,5,3]
order=['early','nu10','cos4','cos6','joint3']
factors=np.column_stack([np.ones(len(raw)),raw[:,3:8]])[:,pick]
rows=np.column_stack([raw[:,:2],raw[:,2,None]*factors]).tolist()
lens={j.split()[0]:[float(x) for x in j.split()[1:]] for j in Path('lensing.txt').read_text().splitlines()[1:18]}
sigma=np.sqrt(np.diag(np.loadtxt('lens_cov.txt')))*1.e7
spectra=np.column_stack([np.loadtxt('lens_data.txt')[:,0],lens['observed'],sigma,*[lens[k] for k in order]]).tolist()
costs=np.loadtxt('ratio.txt',skiprows=3)[::3][:,1:][:,pick].tolist()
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





assert len(rows)==16 and len(spectra)==9 and len(costs)==3
assert count==199
for i in range(5):
    a,b,c=[row[2+i] for row in rows if row[0] in (18.,24.,32.)]
    assert abs(b/(a*c)**.5-costs[0][i])<1.e-6
print(count,'numbers verified in the interactive comparison.')
if '--previous' in sys.argv:
    print('Replaying thirty-five earlier editions.',flush=True)
    subprocess.run([sys.executable,'-B','verify.py','--previous']+(['--lean'] if '--lean' in sys.argv else []),
                   cwd=root.parent/'Departure',check=True)
print('Replay complete.')
