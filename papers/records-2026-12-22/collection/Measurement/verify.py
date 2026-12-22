"""Run from Measurement, with all directories extracted together."""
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
for base,n in [('Canonical',8),('Sharing',8)]:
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
for file,expected in [
    ('Plan.md','32B956A0F5734D4ABC8D498E3F2A2D83CBC258C17F467926DE3D971CF8F96AFB'),
    ('worms.py','6BBBF0003EAD788CDF96B984DA698B9003C3F3C7528204AB69A4FFA943319E18'),
    ('simulate.py','77B3929F6EF65CA7652330516EA08C14F2BE85B5BEB3D4ADD5E85A51909A433C')]:
    assert hashlib.sha256(Path(file).read_bytes()).hexdigest().upper()==expected
import numpy as np
from analyze import read as read_hist, tasks, offsets
from size import read as read_spin
import clusters,double,longer,simulate,dilate,large,retune,interval,origin
seeds=set()
allrows={}
for name,design,n in [('streams',tasks,108),('offsets',offsets,18),('dilate',dilate.tasks,54),
                      ('large',large.tasks,18),('retune',retune.tasks,12),('interval',interval.tasks,204),
                      ('origin',origin.tasks,12)]:
    data=read_hist(name+'.txt',design())
    assert len(data)==n
    seeds.update(s[0][-1] for s in data)
    allrows[name]=data
assert sum(s[0][7] for v in allrows.values() for s in v)==113112000
spins=[]
for name,design,n in [('clusters',clusters.plan,32),('double',double.plan,32),('longer',longer.plan,48)]:
    data=[row for group in read_spin(name+'.txt',design()) for row in group]
    assert len(data)==n
    seeds.update(s[0][4] for s in data)
    spins.extend(data)
assert sum(s[0][6]*s[0][7] for s in spins)==49920000 and len(seeds)==538
print('538 distinct stream seeds, charge histograms and spin blocks checked.',flush=True)
def replay(name):
    out=subprocess.check_output([sys.executable,'-B',name+'.py'],text=True)
    assert out==Path(name+'.txt').read_text(encoding='ascii'),name
    print(name,'verified',flush=True)
for name in ('analyze','inside','shape','size','recheck'):
    replay(name)
if '--full' in sys.argv:
    for name in ('controls','predict','pair','ruler','scale','response'):
        replay(name)
    row=next(r for r in allrows['streams'] if r[0][0]==63 and r[0][4]==60)
    assert json.loads(json.dumps(simulate.simulate(tuple(row[0]))))==row
    assert json.loads(json.dumps(clusters.measure(tuple(spins[0][0]))))==spins[0]
    print('Two selected streams replayed exactly.',flush=True)
from pathlib import Path
from analyze import results
import json
response=[list(map(float,s.split())) for s in Path('response.txt').read_text().split('min_side_doubled\n')[1].splitlines()[:12]]
out=[]
for m,t,q,y,se,*rest,a,b in list(results())[:12]:
    r=next(x for x in response if x[:2]==[m,q])
    out.append([m,q,y,se,a,b]+r[5:9])
shapes=[]
for l in Path('shape.txt').read_text().splitlines()[1:5]:
    v=list(map(float,l.split()))
    shapes.append([int(v[0])]+[x if x==x else None for x in v[5:]])
html=Path('index.html').read_text(encoding='utf8')
assert out==json.loads(re.search(r'const rows=(.*?);',html)[1])
assert shapes==json.loads(re.search(r'const shapes=(.*?);',html)[1])
assert len(out)==12
assert all(abs(r[6]-r[8])<abs(r[6]-r[9]) and ((r[6]<r[9])==(r[1]==16)) for r in out)
assert all(abs(r[3]-r[-2])<abs(r[3]-r[-1]) for r in results())
pair=[list(map(float,l.split())) for l in Path('pair.txt').read_text().splitlines()[1:]]
assert len(pair)==48 and sum(abs(r[6]-r[-2])<abs(r[6]-r[-1]) for r in pair[:36])==36
assert sum(abs(r[6]-r[-2])<abs(r[6]-r[-1]) for r in pair[36:])==11
print('Chart and rankings checked.',flush=True)
if '--previous' in sys.argv:
    subprocess.run([sys.executable,'-B','verify.py'],cwd=root.parent/'Charge',check=True)
print('Verification passed.')
