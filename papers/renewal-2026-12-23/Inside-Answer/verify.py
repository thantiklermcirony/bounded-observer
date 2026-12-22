"""Verify the local note. Use --lean for a clean nine-file replay with Mathlib available."""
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
for name in ["Routing","Gates","Clean","Ground","Answer","Bounds","Access","Meter","Control"]:
    loc=root
    source=(loc/(name+'.lean')).read_text(encoding='utf8')
    thms=[name+'.'+x for x in re.findall(r'^theorem (\w+)',source,re.M)]
    assert re.findall(r'^#print axioms (.+)$',source,re.M)==thms
    assert not re.search(r'\b(sorry|axiom|admit)\b',source)
    reports[name]=(loc/(name+'-log.txt')).read_text(encoding='ascii').splitlines()
    assert reports[name]==[f"'{t}' does not depend on any axioms" if t=='Control.totals' else f"'{t}' depends on axioms: "+'[propext, Classical.choice, Quot.sound]' for t in thms]
assert sum(map(len,reports.values()))==65
print(len(names),'file digests, local references and 65 printed reports match.',flush=True)
assert {f.stem for f in root.glob('*.lean')}==set(reports)
for html in root.glob('*.html'):
    for link in re.findall('href="([^"]+)"',html.read_text(encoding='utf8')):
        assert link in names or link.startswith('https://'),link
if not options.portable:
  for job in ('reader','windows'):
    r=subprocess.check_output([sys.executable,'-B',job+'.py'],text=True,env=env)
    assert r==(root/(job+'.txt')).read_text(encoding='ascii')
    print(job,'transcript matched.',flush=True)
  with tempfile.TemporaryDirectory() as folder:
    r=subprocess.check_output([sys.executable,'-B','local.py','--emit',folder],text=True,env=env)
    assert r==(root/'local.txt').read_text(encoding='ascii')
    for name in ['encoder.json','decoder.json']:
        assert (Path(folder)/name).read_bytes()==(root/'controls'/name).read_bytes()
    print('Local rotations and both exported controls matched.',flush=True)
if options.lean:
    with tempfile.TemporaryDirectory() as tmp:
        env['LEAN_PATH']=tmp+os.pathsep+env.get('LEAN_PATH','')
        for name,expected in reports.items():
            r=subprocess.run(['lean','-j4','-DwarningAsError=true','-o',str(Path(tmp)/(name+'.olean')),name+'.lean'],env=env,capture_output=True)
            if r.stderr or r.returncode:raise RuntimeError((r.stdout+r.stderr).decode('utf8',errors='replace'))
            assert r.stdout.decode('utf8').splitlines()==expected
            print(name,len(expected),'recompiled.',flush=True)
else:print('Compiler replay requires --lean.')
