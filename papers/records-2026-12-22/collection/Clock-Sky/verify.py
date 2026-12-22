"""Run in the extracted Clock-Sky folder with Python, NumPy and SciPy."""
from pathlib import Path
import hashlib,sys,os,re,difflib,subprocess
root=Path(__file__).resolve().parent
if not __debug__:raise RuntimeError('Re-enable assertions')
os.environ.update(PYTHONUTF8='1',OPENBLAS_NUM_THREADS='2')
manifest=root/'SHA256SUMS.txt'
if manifest.exists():
    for row in manifest.read_text(encoding='utf8').splitlines():
        h,f=row.split('  ')
        assert hashlib.sha256((root/f).read_bytes()).hexdigest()==h,f
    print('manifest checks passed')
for p in root.iterdir():
    if p.suffix not in {'.html','.md'}:continue
    for pair in re.findall(r'\]\(([^)]+)\)|href="([^"]+)"',p.read_text(encoding='utf8')):
        a=pair[0] or pair[1]
        if not a.startswith(('https://','#')): assert (root/a.split('#')[0]).is_file(),(p,a)
for n,t in [('Background',3),('Joint',11),('Load',7),('Shell',8),('Turns',9)]:
    src=(root/(n+'.lean')).read_text(encoding='utf8')
    assert not re.search(r'\bsorry\b|\badmit\b|\baxiom\b',src)
    logs=(root/(n+'-log.txt')).read_text(encoding='utf8')
    if '--lean' in sys.argv:
        out=subprocess.run(['lean','-j3','-DwarningAsError=true',n+'.lean'],cwd=root,check=True,capture_output=True,text=True)
        assert out.stdout.splitlines()==logs.splitlines() and not out.stderr
    assert len(logs.splitlines())==src.count('#print axioms')==t
    assert all(l.endswith(('depends on axioms: [propext]','depends on axioms: [propext, Classical.choice, Quot.sound]')) for l in logs.splitlines())
    print(n,t,'verified compile' if '--lean' in sys.argv else 'archived log entries',flush=True)
for n in ('turns','cross','tensor','repair','sky','shell','material'):
    result=subprocess.check_output([sys.executable,'-B',n+'.py'],text=True,encoding='utf8',cwd=root)
    ref=(root/(n+'.txt')).read_text(encoding='utf8')
    if result!=ref:
        print('\n'.join(list(difflib.unified_diff(ref.splitlines(),result.splitlines()))[:10]))
        raise ValueError(n+' differs from archived output')
    print(n,len(result.splitlines()),'lines match',flush=True)
print('All seven numerical results reproduced.')
