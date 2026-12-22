"""Run from Adaptation, with all directories extracted together."""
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
for base,n in [('Learn',12),('Merge',10)]:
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
stored=json.loads(re.search(r'const scores=(.*?);',html)[1])
for i,base in enumerate(('replay','second')):
    saved=Path(base+'.txt').read_text(encoding='ascii')
    row=saved.splitlines()[-1].split()
    assert row[0]=='all'
    assert [int(row[1]),float(row[6]),float(row[4])]==stored[i]
    plan=['Plan.md','SecondPlan.md'][i]
    assert hashlib.sha256(Path(plan).read_bytes()).hexdigest()==saved.splitlines()[1].split()[-1]
    if '--data' in sys.argv:
        argv=[sys.executable,'-B',base+'.py']
        if '--inputs' in sys.argv:
            argv.append(sys.argv[sys.argv.index('--inputs')+1+i])
        assert subprocess.check_output(argv,text=True)==saved,base
        print(base,'matched from original data',flush=True)
def numerical(src):
    lines=src.splitlines()
    assert lines[-1]=='All numerical comparisons passed.'
    items=[]
    for i,line in enumerate(lines[1:-1]):
        b,s,x,y,z=map(float,line.split())
        assert b==i//5+1 and s==2*(i%5)-4
        assert abs(z-y)<.00001 and abs(z-x)<.005
        items.append(z)
    assert len(items)==10
    return items
prior=numerical(Path('strip.txt').read_text())
if '--waves' in sys.argv:
    new=numerical(subprocess.check_output([sys.executable,'-B','strip.py'],text=True))
    assert max(abs(a-b) for a,b in zip(new,prior))<.0000001
    print('10 wave scores within tolerance',flush=True)
if '--previous' in sys.argv:
    subprocess.run([sys.executable,'-B','verify.py'],cwd=root.parent/'Correction',check=True)
print('Verification passed.')
