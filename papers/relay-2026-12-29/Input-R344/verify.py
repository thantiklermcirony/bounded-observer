"""Offline R344 input companion replay. See README.md for coverage."""
from pathlib import Path
import argparse,hashlib,os,re,subprocess as sp,sys
args=argparse.ArgumentParser()
args.add_argument('--lean',action='store_true')
opt=args.parse_args()
if not __debug__:raise RuntimeError("Assertions required.")
root=Path(__file__).resolve().parent
def read(p):return (root/p).read_text(encoding='utf8')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
files=sorted([p for p in root.glob('*') if p.is_file() and p.name!='SHA256SUMS.txt'],key=lambda p:p.name)
assert read('SHA256SUMS.txt')==''.join(sha(p)+'  '+p.name+'\n' for p in files)
assert sha(root.parent/'Inside-R343/depth.txt')=='77db66b1304a3d88f7aae5fb561752adafefefbe659ff210721b4e8f78b574d2'
for p in root.glob('*.md'):
    for t in re.findall(r'\]\(([^ )]+)\)',read(p)):
        if t.startswith(('https:','#')):continue
        path=(root/t.split('#')[0]).resolve()
        assert path.is_relative_to(root.parent) and path.is_file(),t
    assert all(s.count('$')%2==0 and s.strip()!='$' for s in read(p).splitlines())
    assert read(p).count('$$')%2==0
src=read('Ratio.lean')
assert not re.search(r'\b(sorry|axiom|admit|native_decide)\b',src)
names=re.findall(r'(?m)^#print axioms (\w+)',src)
assert sorted(names)==sorted(re.findall(r'(?m)^theorem (\w+)',src))
report=read('Ratio-log.txt').strip().splitlines()
assert len(names)==len(report)==12
for n,line in zip(names,report):
    assert line.startswith("'Ratio344."+n+"' ")
    if line.endswith('does not depend on any axioms'):continue
    assert set(line.split('depends on axioms: [')[1].rstrip(']').split(', '))<={'propext','Classical.choice','Quot.sound'}
print(len(files),'files matched, earlier depth report pinned, links and 12 Lean reports checked.')
def run(command,out):
    r=sp.run(command,cwd=root,capture_output=True,encoding='utf8',check=True,
             env={**os.environ,'PYTHONUTF8':'1','PYTHONDONTWRITEBYTECODE':'1'})
    assert r.stdout.strip()==read(out).strip(),(out,r.stdout[:220])
    print(out,'matched')
for name in ('sharp','ratio_trials','sites'):run([sys.executable,'-B',name+'.py'],name+'.txt')
if opt.lean:run(['lean','-j3','-DwarningAsError=true','Ratio.lean'],'Ratio-log.txt')
print("Input comparison complete.")
