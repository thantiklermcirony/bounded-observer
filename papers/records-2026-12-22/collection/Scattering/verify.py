"""Run from Scattering, with all directories extracted together."""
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
for base,n in [('Forget',11),('Link',4)]:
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
for base in ('collision','clock','sumrule','count'):
    out=subprocess.check_output([sys.executable,'-B',base+'.py'],text=True)
    saved=(root/(base+'.txt')).read_text(encoding='ascii')
    assert len(out.splitlines())==len(saved.splitlines())
    for new,prior in zip(out.splitlines(),saved.splitlines()):
        assert len(new.split())==len(prior.split())
        for a,b in zip(new.split(),prior.split()):
            if a!=b:assert abs(float(a)-float(b))<1.1e-7,(base,a,b)
    print(base,'passed',flush=True)
from count import phi,pi,np
html=Path('index.html').read_text(encoding='utf8')
stored=json.loads(re.search(r'const basePhase=(.*?);',html)[1])
assert max(abs(phi(np.linspace(0,14,211),False)/pi-stored))<1.e-10
assert '29.39%' in html and '29.39%' in Path('Inverse.md').read_text(encoding='utf8')
rows=Path('clock.txt').read_text().splitlines()
assert round(100*(float(rows[8].split()[-1])/float(rows[7].split()[-1])-1),2)==29.39
if '--data' in sys.argv:
    idx=sys.argv.index('--inputs')
    paths=[str(Path(s).resolve()) for s in sys.argv[idx+1:idx+3]]
    result=subprocess.check_output([sys.executable,'-B','replay_scatter.py',*paths],text=True)
    assert result==Path('replay_scatter.txt').read_text(encoding='ascii')
    print('Both retrospective checks matched original inputs.',flush=True)
if '--previous' in sys.argv:
    subprocess.run([sys.executable,'-B','verify.py'],cwd=root.parent/'Adaptation',check=True)
print('Verification passed.')
