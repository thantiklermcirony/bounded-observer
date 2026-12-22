"""Extract all thirty-three chapters together. Run here with Python assertions enabled."""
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
for n,t in [('Origin',24)]:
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
for n in ('ceiling','kinetic','start','power','stream','basin','hill'):
    result=subprocess.check_output([sys.executable,'-B',n+'.py'],text=True,encoding='utf8',cwd=root)
    ref=(root/(n+'.txt')).read_text(encoding='utf8')
    if result!=ref:
        print('\n'.join(list(difflib.unified_diff(ref.splitlines(),result.splitlines()))[:12]))
        raise ValueError(n+' differs from archived output')
    print(n,len(result.splitlines()),'lines match',flush=True)
from pathlib import Path
import json,stream,kinetic
rows=stream.table()
spectra=[[float(v) for v in l.split()] for l in Path('hill.txt').read_text().splitlines()[6:20]]
costs=kinetic.table()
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



assert len(rows)==16 and len(spectra)==14 and len(costs)==13
assert [rows[i][1] for i in (2,10)]==[36,36]
assert rows[2][2]>3.34 and rows[10][2]>2.28 and rows[-1][2]<1
assert max(a[2] for a in spectra)<8e-47 and all(abs(a[3]-.6)<.001 for a in spectra[3:11])
assert costs[0][1]==costs[-1][1]==1 and costs[-1][2]==2
print(count,'numbers verified in the interactive comparison.')
if '--previous' in sys.argv:
    print('Replaying thirty-two earlier editions.',flush=True)
    subprocess.run([sys.executable,'-B','verify.py','--previous']+(['--lean'] if '--lean' in sys.argv else []),
                   cwd=root.parent/'Selection',check=True)
print('Replay complete.')
