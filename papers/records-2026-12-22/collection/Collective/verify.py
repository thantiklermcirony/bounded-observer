"""Run from Collective, with all directories extracted together."""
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
for path in [*root.iterdir(), root.parent/'00-INDEX.md']:
    if path.suffix not in ('.md','.html'):continue
    for pair in re.findall(r'\]\(([^)]+)\)|href="([^"]+)"',path.read_text(encoding='utf8')):
        target=pair[0] or pair[1]
        if not target.startswith(('https://','#',chr(92))):
            assert (path.parent/target.split('#')[0]).is_file(),(path,target)
for base,n in [('Signal',24),('Feedback',12),('Three',14)]:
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

for name in ['feedback','restart','history','register','learn','collider']:
    out=subprocess.check_output([sys.executable,'-B',name+'.py'],text=True)
    assert out==Path(name+'.txt').read_text(encoding='ascii'),name
    print(name,'reproduced',flush=True)
if '--previous' in sys.argv:
    subprocess.run([sys.executable,'-B','verify.py'],cwd=root.parent/'Reference',check=True)
print('Collective verification passed.')