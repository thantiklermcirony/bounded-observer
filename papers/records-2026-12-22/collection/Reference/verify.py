"""Run from Reference, with all directories extracted together."""
from pathlib import Path
import hashlib, re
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
for path in [*root.iterdir(), root.parent/'00-START.md']:
    if path.suffix not in ('.md','.html'):continue
    for pair in re.findall(r'\]\(([^)]+)\)|href="([^"]+)"',path.read_text(encoding='utf8')):
        target=pair[0] or pair[1]
        if not target.startswith(('https://','#',chr(92))):
            assert (path.parent/target.split('#')[0]).is_file(),(path,target)
for base,n in [('Lines',5),('Trace',15)]:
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

for name in ['weights','bounds','record']:
    out=subprocess.check_output([sys.executable,'-B',name+'.py'],text=True)
    assert out==Path(name+'.txt').read_text(encoding='ascii'),name
    print(name,'reproduced',flush=True)
from record import mark
from math import pi
page=Path('index.html').read_text(encoding='utf8')
assert 'const charges=[1,-5,7,-11,13]' in page
assert abs(mark(1,pi)-1)<1e-15
assert all(mark(q,i*pi/100)<=1/577 for q in (-5,7,-11,13) for i in range(201))
if '--previous' in sys.argv:
    subprocess.run([sys.executable,'-B','verify.py'],cwd=root.parent/'Matter',check=True)
print('Reference verification passed.')
