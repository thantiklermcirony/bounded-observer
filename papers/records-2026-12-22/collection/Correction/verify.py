"""Run from Correction, with all directories extracted together."""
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
for base,n in [('Feedback',10),('Levels',7)]:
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
for base in ['bounds']:
    out=subprocess.check_output([sys.executable,'-B',base+'.py'],text=True)
    assert out==(root/(base+'.txt')).read_text(encoding='ascii'),base
    print(base,'matches',flush=True)
html=(root/'index.html').read_text(encoding='utf8')
stored=json.loads(re.search(r'const rows=(.*?);',html)[1])
expected=[list(map(float,l.split()[1:])) for l in Path('bounds.txt').read_text().splitlines() if l.startswith('row ')][1:]
assert stored==expected and [s[0] for s in stored]==[7,8,10,12]
def waves(log):
    result=[]
    for block in log.split('n 256 center ')[1:]:
        data=[list(map(float,l.split()[1:])) for l in block.splitlines()[1:4]]
        assert len(data)==3 and all(len(d)==4 for d in data)
        assert float(block.splitlines()[4].split()[-1])<.0016
        result.extend(x for row in data for x in row)
    assert len(result)==24 and 'Refinement checks passed.' in log
    return result
previous=waves(Path('waves.txt').read_text())
for i in range(3):
    for j,k in [(0,1),(1,2),(3,3)]:
        nums=stored[j]
        assert nums[5+2*i]<previous[4*i+k]<nums[6+2*i]
print('Four display rows and archived wave checks passed.',flush=True)
if '--waves' in sys.argv:
    fresh=waves(subprocess.check_output([sys.executable,'-B','waves.py'],text=True))
    assert max(abs(x-y) for x,y in zip(fresh,previous))<2e-6
    print('Recomputed 24 fine-grid wave ratios within tolerance.',flush=True)
if '--previous' in sys.argv:
    subprocess.run([sys.executable,'-B','verify.py'],cwd=root.parent/'Winding',check=True)
