"""Run from Clock-Test, with all directories extracted together."""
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
for base,n in [('Clock',8),('Tangent',5)]:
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
from pathlib import Path
import json
trials=[list(map(float,line.split())) for line in Path('bit.txt').read_text().splitlines() if len(line.split())==6 and line[0] in '89']
assert len(trials)==14 and all(r[0] in [8,9] for r in trials)
rates=[list(map(float,line.split()[3:])) for line in Path('release.txt').read_text().splitlines() if line.startswith(('release left ','release right ')) and len(line.split())==7]
assert len(rates)==8

html=Path("index.html").read_text(encoding="utf8")
for name,expected in [('trials',trials),('rates',rates)]:
    assert json.loads(re.search('const '+name+r'=(.*?);',html)[1])==expected
assert all(abs((row[3]+row[4])/2-row[5])<1.1e-8 for row in trials)
assert all(row[5]>.92 if row[2]<1.e-4 else row[5]<.64 for row in trials if row[1]==0)
from concurrent.futures import ThreadPoolExecutor
import tempfile
import stretch
def run(base):
    with tempfile.TemporaryDirectory() as folder:
        args=[sys.executable,'-B',base+'.py']
        ticks=Path(folder)/'ticks.txt'
        if base=='release':args.append(str(ticks))
        out=subprocess.check_output(args,text=True)
        assert out==Path(base+'.txt').read_text(encoding='ascii'),base
        if base=='release':
            assert ticks.read_bytes()==Path('ticks.txt').read_bytes()
        print(base,'reproduced',flush=True)
for base in ('compare','rotor','rotation'):run(base)
if '--full' in sys.argv:
    with ThreadPoolExecutor(2) as pool:
        list(pool.map(run,['phase','release','bit','register']))
    for name,fn,design in [('charge',stretch.simulate,stretch.tasks),('spin',stretch.measure,stretch.spins)]:
        row=fn(next(design()))
        assert json.loads(json.dumps(row))==json.loads(Path(name+'.txt').read_text().splitlines()[0])
        print('One seeded',name,'run reproduced.',flush=True)
if '--previous' in sys.argv:
    subprocess.run([sys.executable,'-B','verify.py'],cwd=root.parent/'Measurement',check=True)
print('Clock test verification passed.')
