"""Run from Winding, with all directories extracted together."""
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
for base,n in [('Pair',4),('Mirror',9),('Focus',9)]:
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
for base in ['proof','survey']:
    out=subprocess.check_output([sys.executable,'-B',base+'.py'],text=True)
    assert out==(root/(base+'.txt')).read_text(encoding='ascii'),base
    print(base,'matches',flush=True)
html=(root/'index.html').read_text(encoding='utf8')
stored=json.loads(re.search(r'const trials=(.*?);',html)[1])
expected=[[int(l.split()[1]),*map(float,l.split()[2:])] for l in Path('proof.txt').read_text().splitlines() if l.startswith('case ')]
assert stored==expected and len(stored)==5
table=Path('Switch.md').read_text(encoding='utf8')
for y,a,b,c,d in stored:
    assert a<b and c<d and (b<.28 or a>.28) and (d<.28 or c>.28)
    assert (a>.28)==(y<76) and (c>.28)==(y<=76)
    assert f'| {y} | {a:.6f}–{b:.6f} | {c:.6f}–{d:.6f} |' in table
print('All five displayed cases match the enclosures.',flush=True)
if '--previous' in sys.argv:
    subprocess.run([sys.executable,'-B','verify.py'],cwd=root.parent/'Inside-Forecast',check=True)
