"""R360 offline replay. Lean mode requires the pinned InsideKernel environment."""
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
pins={
    'Inside-R359': '7ea2316ff852c0ae0840a9c6886b881d7fdeda6f1aacdeac3590cbc91463fe02',
    'Inside-R358': '59a9ba6d790d3879c01dba0e75b45bf095dd581822518a88f6abfa69e06adf06',
    'Inside-R339': '255dde247a1b0bbb2fda428a061d2ddc06e297c9fcc7b4858cb40feee50a2006',
    'Inside-R357': '221a8a201f1db1ef88aaaed605011a6ea44a78f1fe594284eae3eaaea4e5044a',
    'Inside-R356': '0b9ba78dcfa1b5f25aaeed629d3551633fb17eaa353fec20e2a4a3e5da2ab298',
    'Inside-R355': '191566d0baa14d7817f9112f88be87ff43ac002d33361f39939f52f6541e875b',
    'Inside-R354': '400b6be35943f2a259cb30258462141b819012baf53a6ca36809d235cd28ff43',
    'Inside-R353': 'b346f78a1fe176ac0033ec9d5e357d09fd6875f1cf82861f450c4620e3ab0046',
    'Source-R352': '51cd2872630e228cf3dc1973c8175a73fc6504e32256467e9822694b2f65ad9b',
    'Inside-R352': '817a82480de6fe17ef74454f73a22e4de1eac20275d8d2f834a8aee9d1d8851d',
    'Load-R351': 'ba7193187775a7517434bc603becc98cc403cbb551b1c9bca7ccbc19684023f2',
    'Inside-R351': 'e21c5ccb9943971ae4d207533c1715e48e79456c2b3259a46f738c2dd590fe3c',
    'Inside-R350': '8e4082ed2c6e8d809550f75406a9ec5911a00c096862a6b884c355980bcf86ff',
    'Inside-R349': '4bf88619756d0c3fe57061b15a11ae6f096e9147a189569c5c871abb2f4226ee',
    'Tally-R349': '3dde59e33066cb7353c3dea65b170a0bc19f004a481e4d0e423732300b5efbd1',
    'Inside-R348': 'bbc44ef9a862d5c379648b3f5485896c57640699b32561b38249c51b29ab783b',
    'Inside-R347': '0e6019484081c2b276901e73478eec2c6c398fa1275dc5e35eb335c65d22fc79',
    'Inside-R346': '3ac475ed1f6f0d644208bba66ffb91f8819ab33bdf89fb55017fd4d688212056',
    'Inside-R345': '8a67a64ceef3927a4bd1f48d6a8734a50f24d7507f712deae02386693cf745e4',
    'Inside-R341': 'a94e1a0aa50b1c69a34593040ea3166ffc553f46f4993f21db5570cc6c487def',
    'Inside-R342': 'f2256b9067a387a7d167b89e866ca8afc5fe27db7414d7ecd24db3b0d7d60a00',
    'Inside-R343': '26cf477597f9d0cf1561481b732fca1d0c1e2c45b45506966ff40033a4d8b64d',
    'Two-copies-R343': '8bdc2fdee704745faa372ece3353e59f3a2888dfa7e8e9ae892aaf1c363b66e3',
    'Inside-R344': '0f3048dcb40103daea4843e6c27b92cee1bf89ec6242e228c5d9d887a469433d',
    'Input-R344': 'fd0f4eb67403b5a6dc2bb94abce5da41b9a2424fd626cb1a6e06e0f830e01868',
}
allowed=[root]
for base,pin in pins.items():
    folder=root.parent/base
    listing=''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.relative_to(folder).as_posix()+'\n'
       for p in sorted(folder.rglob('*'),key=lambda p:p.relative_to(folder).as_posix())
       if p.is_file() and '__pycache__' not in p.parts)
    assert hashlib.sha256(listing.encode()).hexdigest()==pin,base
    allowed.append(folder)
print("Twenty-five reference folders match the archived edition.")
expected=read('SHA256SUMS.txt')
actual=''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.relative_to(root).as_posix()+'\n'
  for p in sorted(root.rglob('*'),key=lambda p:p.relative_to(root).as_posix())
  if p.is_file() and p!=root/'SHA256SUMS.txt' and '__pycache__' not in p.parts)
assert expected==actual
for p in root.rglob('*.md'):
    for url in re.findall(r'\]\(([^ )]+)\)',read(p)):
        if not url.startswith(('https:', '#')):
            target=(p.parent/url.split('#')[0]).resolve()
            assert target.is_file() and any(target.is_relative_to(a) for a in allowed),url
    assert all(line.count('$')%2==0 and line.strip()!='$' for line in read(p).splitlines())
    assert read(p).count('$$')%2==0
def lean_report(base,ns,n):
    src=read(base+'.lean')
    assert not re.search(r'\b(sorry|axiom|admit|native_decide)\b',src)
    lines=read(base+'-log.txt').strip().splitlines()
    names=[k if '.' in k else ns+'.'+k for k in re.findall('(?m)^#print axioms (.*)$',src)]
    assert len(lines)==len(names)==n
    assert sorted(ns+'.'+k for k in re.findall(r'(?m)^theorem ([\w.]+)',src))==sorted(names)
    for line,name in zip(lines,names):
        assert line.startswith("'"+name+"' ")
        if line.endswith('does not depend on any axioms'):continue
        deps=line.split('depends on axioms: [')[1].rstrip(']').split(', ')
        assert set(deps)<={'propext','Classical.choice','Quot.sound'}
reports={'Late':10,'Clock':12}
for name,count in reports.items():
    lean_report(name,name+'360',count)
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
assert len(list(root.glob('*.lean')))==len(reports)
for name in ('plane','qutrit','matter','seed'):
    run([sys.executable,'-B',name+'.py'],name+'.txt')
if not opt.portable:
    for name in ('clock','late'):
        run([sys.executable,'-B',name+'.py'],name+'.txt',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1')
if opt.browser:
    run([os.getenv('BROWSER_PYTHON',sys.executable),'-B','check_view.py'],'view.txt',BROWSER_PATH=opt.browser)
if opt.lean:
    import tempfile
    # Compile the local modules in dependency order. Use the caller's Lake project
    # as working directory for relative LEAN_PATH entries.
    with tempfile.TemporaryDirectory() as tmp:
        def compile_file(source,output=None):
            cmd=['lean','-j3','-DwarningAsError=true']
            if output is not None:cmd+=['-R',str(source.parent),'-o',str(output)]
            cmd+=[str(source)]
            env={**os.environ,'LEAN_PATH':tmp+os.pathsep+os.environ.get('LEAN_PATH','')}
            a=sp.run(cmd,env=env,encoding='utf8',capture_output=True)
            if a.returncode:raise RuntimeError(a.stdout+a.stderr)
            assert a.stdout.strip()==source.with_name(source.stem+'-log.txt').read_text(encoding='utf8').strip()
            print(source.name,'rebuilt and matched')
        for name in reports:
            compile_file(root/(name+'.lean'),Path(tmp)/(name+'.olean'))
print('R360 replay complete.')
