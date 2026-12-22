"""Extract all twenty-two chapters together. Run here with Python assertions enabled."""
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
for n,t in [('Network',33)]:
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
for n in ('silence','budget','parity','patches','constraint','reference','unknown'):
    result=subprocess.check_output([sys.executable,'-B',n+'.py'],text=True,encoding='utf8',cwd=root)
    ref=(root/(n+'.txt')).read_text(encoding='utf8')
    if result!=ref:
        print('\n'.join(list(difflib.unified_diff(ref.splitlines(),result.splitlines()))[:12]))
        raise ValueError(n+' differs from archived output')
    print(n,len(result.splitlines()),'lines match',flush=True)
import json,silence,parity,budget
rows=[[j/100,silence.signal(j/100)] for j in range(801)]
spectra=[]
for b in range(1,33):
    q,n,p,r,g=silence.tight(b)
    spectra.append([n,float(q),float(p)])
src=(root/'index.html').read_text(encoding='utf8')
for name,ref,width in [('rows',rows,2),('spectra',spectra,3)]:
    saved=json.loads(src.split('const '+name+'=')[1].split(';')[0])
    assert len(saved)==len(ref)
    for line,row in zip(saved,ref,strict=True):
        assert len(line)==width and all(abs(x-y)<=1e-12*abs(y) for x,y in zip(line,row,strict=True))
assert len(rows)==801 and len(spectra)==32
for prob in ('.516974872','.479190620'):
    assert prob in src and prob in (root/'reference.txt').read_text(encoding='utf8')
assert '103/128' in src and '103/128' in (root/'unknown.txt').read_text(encoding='utf8')
print('All 1,698 array values agree. Both input probabilities and clock weight match.')
if '--previous' in sys.argv:
    print('Replaying twenty-one earlier editions.',flush=True)
    subprocess.run([sys.executable,'-B','verify.py','--previous']+(['--lean'] if '--lean' in sys.argv else []),
                   cwd=root.parent/'Local-Clock',check=True)
print('Replay complete.')
