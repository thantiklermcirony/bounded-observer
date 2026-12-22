"""Run from Inside-Forecast, with all directories extracted together."""
from pathlib import Path
import hashlib, io, contextlib, re
import sys,subprocess,os
os.chdir(Path(__file__).resolve().parent)
root=Path(__file__).resolve().parent
if not __debug__:raise RuntimeError('Enable assertions.')
manifest=root/'SHA256SUMS.txt'
if manifest.exists():
    rows=manifest.read_text(encoding='utf8').splitlines()
    for line in rows:
        digest,name=line.split('  ')
        assert hashlib.sha256((root.parent/name).read_bytes()).hexdigest()==digest,name
    print(len(rows),'archive checksums match')
for path in root.iterdir():
    if path.suffix not in ('.md','.html'):continue
    for pair in re.findall(r'\]\(([^)]+)\)|href="([^"]+)"',path.read_text(encoding='utf8')):
        target=pair[0] or pair[1]
        if not target.startswith(('https://','#')):
            assert (root/target.split('#')[0]).is_file(),(path,target)
import json
from pathlib import Path
def results():
    rows=[]
    for line in Path('action.txt').read_text().splitlines():
        if line.startswith('Y '):
            words=line.split()
            y=int(words[1])
            tick=words[-1]
            desc='No reversal' if tick=='none' else 'After '+('%g'%float(tick))+' doublings'
        if line.startswith('edge '):
            vals=list(map(float,line.split()[1:]))
            rows.append([y,desc,*vals[2:6]])
    rows.append([100,'At the decision',-rows[-1][3],-rows[-1][2],*rows[-1][4:]])
    return rows

for base,n in [('Forecast',8),('Barrier',9)]:
    src=(root/(base+'.lean')).read_text(encoding='utf8')
    assert not re.search(r'\bsorry\b|\badmit\b|\baxiom\b',src)
    log=(root/(base+'-log.txt')).read_text(encoding='utf8').splitlines()
    assert len(log)==n==src.count('#print axioms')
    assert all(v.endswith(('does not depend on any axioms','depends on axioms: [propext]','depends on axioms: [propext, Classical.choice, Quot.sound]')) for v in log)
    if '--lean' in sys.argv:
        run=subprocess.run(['lean','-j3','-DwarningAsError=true',base+'.lean'],text=True,capture_output=True)
        if run.returncode or run.stderr:raise RuntimeError(run.stdout+run.stderr)
        assert run.stdout.splitlines()==log
    print(base,n,'recompiled' if '--lean' in sys.argv else 'saved axiom entries',flush=True)
for base in ['certificate','action']:
    out=subprocess.check_output([sys.executable,'-B',base+'.py'],text=True)
    assert out==(root/(base+'.txt')).read_text(encoding='ascii'),base
    print(base,'matches',flush=True)
html=(root/'index.html').read_text(encoding='utf8')
stored=json.loads(re.search(r'const trials=(.*?);',html)[1])
assert stored==results() and len(stored)==7
assert all((t[2]>.28)==(i in (3,5)) for i,t in enumerate(stored))
assert all((t[4]>.28)==(i in (3,4,5,6)) for i,t in enumerate(stored))
assert all(t[3]<.28 or t[2]>.28 for t in stored)
assert all(t[5]<.28 or t[4]>.28 for t in stored)
print('All seven displays match the verified intervals.')
if '--previous' in sys.argv:
    subprocess.run([sys.executable,'-B','verify.py'],cwd=root.parent/'Whole',check=True)
