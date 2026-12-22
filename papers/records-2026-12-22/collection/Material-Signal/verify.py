"""Extract all twenty-three chapters together. Run here with Python assertions enabled."""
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
for n,t in [('MaterialSignal',35)]:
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
for n in ('pulse','gauge','latch','resolution','quantum','tidal','polarization'):
    result=subprocess.check_output([sys.executable,'-B',n+'.py'],text=True,encoding='utf8',cwd=root)
    ref=(root/(n+'.txt')).read_text(encoding='utf8')
    if result!=ref:
        print('\n'.join(list(difflib.unified_diff(ref.splitlines(),result.splitlines()))[:12]))
        raise ValueError(n+' differs from archived output')
    print(n,len(result.splitlines()),'lines match',flush=True)
import json,resolution,math,polarization
from pathlib import Path
from fractions import Fraction as Q
rows=[]
for j in range(301):
    R=10**(-2+j/100)
    rows.append([R]+[resolution.accuracy(1,R,n) for n in (1,16,256)])
spectra=[]
arrivals=[[l*z for z in polarization.t.values(Q(l),l)[:3]] for l in (3,4,6,12)]
C=polarization.t.scale
K=polarization.K
for i in range(101):
    p=Q(i,100)
    def angled(L):
        return 2*p*K+3*(2*p-1)*C*polarization.B(0)/(2*L**2)
    y=8192*math.sqrt(10)*float(15*(K-angled(3))/49)/3
    spectra.append([float(p),y,float(K),float(angled(3)),float(angled(6)),float(6-5*p)]+[float(p*t+(1-p)*s) for t,v,s in arrivals])
spectra.append(spectra[25][:5]+[-4.]+[float(v) for t,v,s in arrivals])

src=(root/'index.html').read_text(encoding='utf8')
for name,ref,width in [('rows',rows,4),('spectra',spectra,10)]:
    saved=json.loads(src.split('const '+name+'=')[1].split(';')[0])
    assert len(saved)==len(ref)
    for line,row in zip(saved,ref,strict=True):
        assert len(line)==width and all(abs(x-y)<=1e-12*abs(y) for x,y in zip(line,row,strict=True))
assert len(rows)==301 and len(spectra)==102
for i,(p,y,k,a,b,s,*j) in enumerate(spectra):
    fit=(4*b-a)/(6*k)
    h=sum(x*w for x,w in zip(j,[-3,16,-36,48]))/25
    t=2*h/(5*k)
    v=4*(fit-t)
    assert abs(fit-p)<1e-12 and abs(v-int(i==101))<1e-12
    assert abs(6-5*fit-35*v/4-s)<1e-12
assert '50.000012%' in src and '0.50000012' in (root/'quantum.txt').read_text(encoding='utf8')
print('All 2224 array entries agree. All 102 mixture reconstructions and the accuracy bound passed.')
if '--previous' in sys.argv:
    print('Replaying twenty-two earlier editions.',flush=True)
    subprocess.run([sys.executable,'-B','verify.py','--previous']+(['--lean'] if '--lean' in sys.argv else []),
                   cwd=root.parent/'Clock-Network',check=True)
print('Replay complete.')
