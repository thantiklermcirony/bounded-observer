"""Verify the local note. Use --lean for a clean 28-file replay with Mathlib available."""
from pathlib import Path
import sys,os,subprocess,tempfile,re,hashlib,argparse

if not __debug__:raise RuntimeError('Enable assertions')
root=Path(__file__).resolve().parent
os.chdir(root)
args=argparse.ArgumentParser(description=__doc__)
args.add_argument('--lean',action='store_true')
args.add_argument('--portable',action='store_true',help='skip the numerical checks')
options=args.parse_args()
manifest=(root/'SHA256SUMS.txt').read_text(encoding='ascii').splitlines()
names={line.split('  ',1)[1] for line in manifest}
assert names=={p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file() and p.name!='SHA256SUMS.txt'}
for line in manifest:
    digest,name=line.split('  ',1)
    assert hashlib.sha256((root/name).read_bytes()).hexdigest()==digest,name
for f in root.glob('*.md'):
    for link in re.findall(r'\]\(([^)]+)\)',f.read_text(encoding='utf8')):
        if link.startswith('https://'):continue
        name,_,ref=link.partition('#')
        assert (root/name).is_file(),link
        if ref:assert (root/name).read_text(encoding='utf8').splitlines()[int(ref[1:])-1].startswith('theorem '),link
env=os.environ.copy()
env.update(PYTHONUTF8='1',OMP_NUM_THREADS='2',OPENBLAS_NUM_THREADS='2')
reports={}
for name in ["WitnessScore","ThreeWaits","CountMotion","Route","OneContact","Ports","Response","Masks","Within","Pulse","Filtered"]:
    loc=root
    source=(loc/(name+'.lean')).read_text(encoding='utf8')
    thms=[name+'.'+x for x in re.findall(r'^theorem (\w+)',source,re.M)]
    assert re.findall(r'^#print axioms (.+)$',source,re.M)==thms
    assert not re.search(r'\b(sorry|axiom|admit)\b',source)
    reports[name]=(loc/(name+'-log.txt')).read_text(encoding='ascii').splitlines()
    assert reports[name]==[f"'{t}' depends on axioms: "+'[propext, Classical.choice, Quot.sound]' for t in thms]
assert sum(map(len,reports.values()))==58
print(len(names),'file digests, local references and 58 printed reports match.',flush=True)
checked=set()
for line in (root/'replay.txt').read_text(encoding='ascii').splitlines():
    status,path,sha=line.split()
    assert status=='verified' and path not in checked
    assert hashlib.sha256((root/path).read_bytes()).hexdigest()==sha,path
    checked.add(path)
assert len(checked)==28 and checked=={x for x in names if x.endswith('.lean')}
for link in re.findall(r'href="([^"]+)"',(root/'index.html').read_text(encoding='utf8')):
    assert link in names or link.startswith('https://'),link
print('Replay record covers all 28 Lean sources. Interactive links match.',flush=True)
if not options.portable:
  for job in ('trial','family','threshold','blur'):
    r=subprocess.check_output([sys.executable,'-B',job+'.py'],text=True,env=env)
    assert r==(root/(job+'.txt')).read_text(encoding='ascii')
    print(job,'transcript matched.',flush=True)
if options.lean:
    subprocess.run([sys.executable,'-B','rebuild.py'],env=env,check=True)
else:print('Use --lean for a new source build.')
