"""Run from Selection-Clock, with all directories extracted together."""
from pathlib import Path
import hashlib, re
import sys,subprocess,os
args = [str(Path(x).resolve()) for x in sys.argv[sys.argv.index('--delft')+1:][:2]] if '--delft' in sys.argv else []
if '--delft' in sys.argv:assert len(args)==2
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
for path in [*root.iterdir(), root.parent/'00-FIRST.md', root.parent/'00-EXPLORE.html']:
    if path.suffix not in ('.md','.html'):continue
    for pair in re.findall(r'\]\(([^)]+)\)|href="([^"]+)"',path.read_text(encoding='utf8').split('<script>')[0]):
        target=pair[0] or pair[1]
        if not target.startswith(('https://','#',chr(92))):
            assert (path.parent/target.split('#')[0]).is_file(),(path,target)
import json
data=json.loads((root.parent/'00-EXPLORE.html').read_text(encoding='utf8').split('const items=',1)[1].split(';\nconst $=',1)[0])
assert len(data)==52 and sum(len(t.split()) for _,_,_,filelist in data for _,t in filelist)==1414
catalog={d+'/'+f for _,_,d,filelist in data for f,_ in filelist}
if manifest.exists():
    assert catalog=={r.split('  ')[1] for r in rows if '/' in r.split('  ')[1]}|{'Selection-Clock/SHA256SUMS.txt'}
print('checked',len(catalog),'catalog paths',flush=True)
for base,n in [('Selection',12)]:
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

for name in ['packing','work','selection','growth','delay','coarse']:
    out=subprocess.check_output([sys.executable,'-B',name+'.py'],text=True)
    assert out==Path(name+'.txt').read_text(encoding='ascii'),name
    print(name,'reproduced',flush=True)
audit=(root/'audit.txt').read_text().splitlines()
names=set()
for line in audit[1:-1]:
    name,n,k,sha=line.split()
    assert n==k and hashlib.sha256((root.parent/name).read_bytes()).hexdigest()==sha
    names.add(name)
assert len(names)==96 and audit[-1]=='files 96 theorem lines 1414 printed 1414 distinct printed names 1414'
if manifest.exists():assert names=={line.split('  ')[1] for line in rows if line.endswith('.lean')}
print('96 formal source hashes checked',flush=True)
if '--audit' in sys.argv:
    out=subprocess.check_output([sys.executable,'-B','audit.py'],text=True).splitlines()
    assert out[1:]==audit[1:]
    print('Whole local Lean collection rebuilt',flush=True)
if '--delft' in sys.argv:
    out=subprocess.check_output([sys.executable,'-B','delft.py',*args],text=True)
    assert out==Path('delft.txt').read_text(encoding='ascii')
    print('Delft archived inputs matched',flush=True)
if '--previous' in sys.argv:
    subprocess.run([sys.executable,'-B','verify.py'],cwd=root.parent/'Locality',check=True)
print('Selection-Clock verification passed.')