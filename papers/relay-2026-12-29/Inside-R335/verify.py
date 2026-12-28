"""R335 offline replay. Lean mode requires the pinned Mathlib environment."""
import argparse,hashlib,os,re,subprocess as sp,sys
from pathlib import Path
root=Path(__file__).resolve().parent
args=argparse.ArgumentParser()
args.add_argument('--portable',action='store_true')
args.add_argument('--lean',action='store_true')
args.add_argument('--browser')
opt=args.parse_args()
if not __debug__ or opt.portable and (opt.lean or opt.browser):
    raise RuntimeError('Assertions required. Use --portable alone.')
def read(p):return (root/p).read_text(encoding='utf8')
expected=read('SHA256SUMS.txt')
actual=''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.relative_to(root).as_posix()+'\n'
  for p in sorted(root.rglob('*'),key=lambda p:p.relative_to(root).as_posix())
  if p.is_file() and p!=root/'SHA256SUMS.txt' and '__pycache__' not in p.parts)
assert expected==actual
for p in root.rglob('*.md'):
    for url in re.findall(r'\]\(([^ )]+)\)',read(p)):
        if not url.startswith(('https:', '#')):
            target=(p.parent/url.split('#')[0]).resolve()
            assert target.is_file() and target.is_relative_to(root),url
    assert all(line.count('$')%2==0 and line.strip()!='$' for line in read(p).splitlines())
    assert read(p).count('$$')%2==0
def lean_report(base,ns,n):
    src=read(base+'.lean')
    assert not re.search(r'\b(sorry|axiom|admit|native_decide)\b',src)
    lines=read(base+'-log.txt').strip().splitlines()
    names=[k if '.' in k else ns+'.'+k for k in re.findall('(?m)^#print axioms (.*)$',src)]
    assert len(lines)==len(names)==n
    assert sorted(ns+'.'+k for k in re.findall(r'(?m)^theorem (\w+)',src))==sorted(names)
    for line,name in zip(lines,names):
        assert line.startswith("'"+name+"' ")
        if line.endswith('does not depend on any axioms'):continue
        deps=line.split('depends on axioms: [')[1].rstrip(']').split(', ')
        assert set(deps)<={'propext','Classical.choice','Quot.sound'}
reports={'Anchor':8,'BellPair':7,'Blocks':5,'Bounds':7,'Cycle':4,'Feedback':7,'Local':6,'Phase':4,'Seven':2,'Shell':6,'Transient':12}
for name,count in reports.items():
    ns={'Local':'Local334','BellPair':'Pair335'}.get(name,name+'335')
    lean_report(name,ns,count)
print(len(expected.splitlines()),"files matched.",sum(reports.values()),"supporting reports checked.")
for page in root.glob('*.html'):
    for target in re.findall(r'''href=["']([^"']+)["']''',read(page)):
        if target.startswith('#'):
            assert 'id="'+target[1:]+'"' in read(page)
        elif not target.startswith('https:'):
            assert (root/target.split('#')[0]).is_file(),target
def run(command,report,**env):
    a=sp.run(command,cwd=root,check=True,encoding='utf8',capture_output=True,
             env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1','PYTHONUTF8':'1',**env})
    assert a.stdout.strip()==read(report).strip(),(command,a.stdout[:240])
    print(report,'matched')
if not opt.portable:
    assert len(list(root.glob('*.lean')))==len(reports)
    for name in ('witness','seven','bell_pair','blocks','feedback','ticks','edge_test'):
        run([sys.executable,'-B',name+'.py'],name+'.txt',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1')
if opt.browser:
    run([os.getenv('BROWSER_PYTHON',sys.executable),'-B','check_motion.py'],'motion.txt',BROWSER_PATH=opt.browser)
if opt.lean:
    for name in reports:run(['lean','-j4','-DwarningAsError=true',name+'.lean'],name+'-log.txt')
print("R335 replay complete.")
