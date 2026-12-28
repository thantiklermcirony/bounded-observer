"""R344 offline replay. Lean mode requires the pinned InsideKernel environment."""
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
prev=root.parent/'Inside-R341'
prior=root.parent/'Inside-R342'
ref=root.parent/'Inside-R343'
pair=root.parent/'Two-copies-R343'
for folder,pin in ((ref,'ae108d73b26cc073cb77108c529ae6bc1d93c4d3f94c117f8b4bf3ffb70decbb'),
                   (prev,'14eed6875f69c31b53e92b9d738d66fadf0ce8868991657f70dc66e058579aa5'),
                   (prior,'a404227c0987c6ca033efe271acfc99948b408b30e4c4f4b37a3d69bf931e2e8')):
    assert hashlib.sha256((folder/'SHA256SUMS.txt').read_bytes()).hexdigest()==pin
    for row in (folder/'SHA256SUMS.txt').read_text(encoding='utf8').splitlines():
        value,file=row.split('  ',1)
        assert hashlib.sha256((folder/file).read_bytes()).hexdigest()==value
expected=read('SHA256SUMS.txt')
actual=''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.relative_to(root).as_posix()+'\n'
  for p in sorted(root.rglob('*'),key=lambda p:p.relative_to(root).as_posix())
  if p.is_file() and p!=root/'SHA256SUMS.txt' and '__pycache__' not in p.parts)
assert expected==actual
for p in root.rglob('*.md'):
    for url in re.findall(r'\]\(([^ )]+)\)',read(p)):
        if not url.startswith(('https:', '#')):
            target=(p.parent/url.split('#')[0]).resolve()
            assert target.is_file() and (target.is_relative_to(root) or target.is_relative_to(prev) or target.is_relative_to(prior) or target.is_relative_to(ref) or target.is_relative_to(pair)),url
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
reports={'Coherent':8,'Contact':8,'Echo':7,'Filter':5,'Marginal':10,'Moments':10,'Rewire':7}
for name,count in reports.items():
    lean_report(name,name+'344',count)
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
    print(Path(report).name,'matched')
for file,sha in {'Pair.md': '0225658a75086bb203690e2895ff1f9fa1d9adb866ef8869bf55d396f45dc66e', 'pair.py': 'f737321c431814105784b514599c3bd5647a28533d1c84d5307ca9eb079f496b', 'pair.txt': 'f760a411e2200985273e7edf237916f2ad2bdae941e45d01bdf3426cd64699da'}.items():
    assert hashlib.sha256((pair/file).read_bytes()).hexdigest()==sha
print('R341, R342, R343 and the exchange companion matched pinned hashes.')
run([sys.executable,'-B',str(ref/'depth.py'),str(prev),str(prior)],ref/'depth.txt')
run([sys.executable,'-B',str(pair/'pair.py')],pair/'pair.txt')
run([sys.executable,'-B','orientation.py',str(prev),str(ref)],'orientation.txt')
for name in ('cycle','robust','local','small','strings'):
    run([sys.executable,'-B',name+'.py'],name+'.txt')
if not opt.portable:
    assert len(list(root.glob('*.lean')))==len(reports)
    for name in ('rewire','flag','contact'):
        run([sys.executable,'-B',name+'.py',str(prev)],name+'.txt',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1')
if opt.browser:
    run([os.getenv('BROWSER_PYTHON',sys.executable),'-B','check_view.py'],'view.txt',BROWSER_PATH=opt.browser)
if opt.lean:
    for name in reports:run(['lean','-j4','-DwarningAsError=true',name+'.lean'],name+'-log.txt')
print("R344 replay complete.")
