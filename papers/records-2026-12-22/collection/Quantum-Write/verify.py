"""Extract all twenty-seven chapters together. Run here with Python assertions enabled."""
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
for n,t in [('QuantumWrite',50)]:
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
for n in ('escape','bit','uniform','geometry','jacobi','selection','marks','witness'):
    result=subprocess.check_output([sys.executable,'-B',n+'.py'],text=True,encoding='utf8',cwd=root)
    ref=(root/(n+'.txt')).read_text(encoding='utf8')
    if result!=ref:
        print('\n'.join(list(difflib.unified_diff(ref.splitlines(),result.splitlines()))[:12]))
        raise ValueError(n+' differs from archived output')
    print(n,len(result.splitlines()),'lines match',flush=True)
from pathlib import Path
import json,bit,selection
rows=[selection.trace(j) for j in [0,*range(400,501)]]
spectra=[bit.row(i) for i in range(251)]
costs=[bit.scale(i) for i in range(100,501)]

src=(root/'index.html').read_text(encoding='utf8')
for name,ref,width in [('rows',rows,130),('spectra',spectra,5),('costs',costs,5)]:
    saved=json.loads(src.split('const '+name+'=')[1].split(';')[0])
    assert len(saved)==len(ref)
    for line,row in zip(saved,ref,strict=True):
        assert len(line)==width and all(abs(x-y)<=1e-12*abs(y)+1e-15 for x,y in zip(line,row,strict=True))
assert len(rows)==102 and len(spectra)==251 and len(costs)==401
assert rows[0][-1]>1.57 and rows[1][-1]<.41 and rows[-1][-1]>.387
assert all(a[-1]>b[-1] for a,b in zip(rows,rows[1:]))
assert all(r[3]>.1 and r[4]<-.1 for r in spectra[100:])
for r in rows[1:]:
    t=r[-1]
    for n in range(1,13):
        k,i=divmod(64*n,128)
        m=(k*t+(t-r[129-i] if k%2 else r[1+i]))/n
        assert (m>.7*t if n==1 else m<=.6*t)
assert all(abs(e/d-100)<1e-8 and abs(g/f-10000)<1e-8 for a,d,e,f,g in costs)
print('All 16520 embedded values and model comparisons passed.')
if '--previous' in sys.argv:
    print('Replaying twenty-six earlier editions.',flush=True)
    subprocess.run([sys.executable,'-B','verify.py','--previous']+(['--lean'] if '--lean' in sys.argv else []),
                   cwd=root.parent/'Local-Record',check=True)
print('Replay complete.')
