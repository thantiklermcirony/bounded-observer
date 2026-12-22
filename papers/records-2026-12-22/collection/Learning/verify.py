"""Run from Learning, with all directories extracted together."""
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
for base,n in [('Forecast',6),('Order',6)]:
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
from concurrent.futures import ThreadPoolExecutor
import tempfile
def read(name):
    return (root/(name+'.txt')).read_text(encoding='ascii').splitlines()[1:]
def cells(line):
    return [float(v) for v in line.split()[2:]]
trials=[cells(row) for row in read('sum_all') if row.startswith('8 left ') and row.split()[3]=='65536']
selfcal=[cells(row) for row in read('self_read') if row.startswith('8 left ')]
late=[[r.split()[2],*map(float,r.split()[4:])] for r in read('test') if r.startswith('later 8 ')]
assert len(trials)==4 and len(selfcal)==17 and len(late)==7
assert all(row[-1]<=row[-2] for row in selfcal)
assert all(a[-1]<=b[-1] for a,b in zip(selfcal,selfcal[1:]))
assert max(trials[-1][2:5])<.52<.78<trials[-1][6]<selfcal[-1][-1]
assert max(abs(x[6]+x[-1]-1) for x in trials)<2.e-7
html=Path("index.html").read_text(encoding="utf8")
for name,expected in [('trials',trials),('selfcal',selfcal),('late',late)]:
    assert json.loads(re.search('const '+name+r'=(.*?);',html)[1])==expected
from sum_all import solve,brute,family
z,_=family(8,'left',8)
assert abs(solve(z,1)[1]-sum(map(brute,z))/8)<2e-13
for a,b in zip(read("sum_all"),read("test")):
    assert a.split()[:4]==b.split()[1:5]
    assert abs(float(a.split()[8])-float(b.split()[11]))<.003
def run(base):
    outfile={'world':'tracks.txt','birth':'release-data.txt'}.get(base)
    with tempfile.TemporaryDirectory() as tmp:
        out=subprocess.check_output([sys.executable,'-B',str(root/(base+'.py'))],cwd=tmp if outfile else root,text=True)
        assert out==(root/(base+'.txt')).read_text(encoding='ascii'),base
        if outfile:assert (Path(tmp)/outfile).read_bytes()==(root/outfile).read_bytes()
    print(base,'reproduced',flush=True)
run('self_read')
if '--full' in sys.argv:
    with ThreadPoolExecutor(2) as pool:
        list(pool.map(run,['world','birth','sum_all','test','contact','change']))
if '--previous' in sys.argv:
    subprocess.run([sys.executable,'-B','verify.py'],cwd=root.parent/'Clock-Test',check=True)
print('Learning verification passed.')
