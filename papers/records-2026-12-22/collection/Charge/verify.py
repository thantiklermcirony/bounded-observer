"""Run from Charge, with all directories extracted together."""
from pathlib import Path
import hashlib, json, re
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
for base,n in [('Charge',8),('Twist',5)]:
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
for base in ('finite','gaps'):
    out=subprocess.check_output([sys.executable,'-B',base+'.py'],text=True)
    assert out==Path(base+'.txt').read_text(encoding='ascii'),base
    print(base,'verified',flush=True)
html=Path('index.html').read_text(encoding='utf8')
rows=json.loads(re.search(r'const rows=(.*?);',html)[1])
assert rows==[list(map(float,l.split())) for l in Path("finite.txt").read_text().splitlines()[2:38]]
assert [int(r[0]) for r in rows]==[*range(2,65,2),80,96,112,128]
assert [r[0] for r in rows if r[5]>0][0]==60 and rows[-1][5]>1.625
assert all(r[3]>r[2] for r in rows)
assert int(re.search(r'id="q" min="0" max="(\d+)"',html)[1])==len(rows)-1
if '--previous' in sys.argv:
    subprocess.run([sys.executable,'-B','verify.py'],cwd=root.parent/'Scattering',check=True)
print('Verification passed.')
