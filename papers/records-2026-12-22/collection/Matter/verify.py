"""Run from Matter, with all directories extracted together."""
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
for path in [*root.iterdir(), root.parent/'README.md']:
    if path.suffix not in ('.md','.html'):continue
    for pair in re.findall(r'\]\(([^)]+)\)|href="([^"]+)"',path.read_text(encoding='utf8')):
        target=pair[0] or pair[1]
        if not target.startswith(('https://','#',chr(92))):
            assert (path.parent/target.split('#')[0]).is_file(),(path,target)
for base,n in [('Pairing',9),('Cut',7)]:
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

old={'Matter.lean':'01859fc4f4a73c282ca7ecf3f80e0276a5faca4cbedd9d8a2118a5210400aca9',
     'Matter.md':'441ae1874b366152a765668655d6a11a7293f5aca3c700ea88af4530c51b7340',
     'matter.py':'18a2833c9e40cac94c1b08eaa39ce52ec1f923ba0085f3ec687e8b25bd65f041'}
for path,digest in old.items():assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==digest
if '--lean' in sys.argv:
    subprocess.run(['lean','-j3','-DwarningAsError=true','Matter.lean'],check=True)
    print('Archived Matter.lean recompiled.',flush=True)
for name in ['orbit','audit','spectrum','counter','tests','running']:
    out=subprocess.check_output([sys.executable,'-B',name+'.py'],text=True)
    assert out==Path(name+'.txt').read_text(encoding='ascii'),name
    print(name,'reproduced',flush=True)
subprocess.run([sys.executable,'-B','matter.py'],check=True,stdout=subprocess.DEVNULL)
page=Path('index.html').read_text(encoding='utf8')
from running import couplings,A,S,ALPHA,skew,pi
a=couplings(A,S,ALPHA)
assert all(abs(x-y)<1e-8 for x,y in zip(json.loads(re.search('const inputs=(\\[.*?\\])',page)[1]),a))
assert abs(float(re.search('span=([.0-9]+);',page)[1])-2*pi*skew(a)/(352/15))<1.e-8
if '--previous' in sys.argv:
    subprocess.run([sys.executable,'-B','verify.py'],cwd=root.parent/'Learning',check=True)
print('Matter verification passed.')
