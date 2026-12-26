"""R225 offline replay. Lean mode requires the pinned Mathlib environment."""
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
    assert [ns+'.'+k for k in re.findall(r'(?m)^theorem (\w+)',src)]==names
    for line,name in zip(lines,names):
        assert line.startswith("'"+name+"' ")
        if line.endswith('does not depend on any axioms'):continue
        deps=line.split('depends on axioms: [')[1].rstrip(']').split(', ')
        assert set(deps)<={'propext','Classical.choice','Quot.sound'}
reports={'Orient':20}
for name,count in reports.items():lean_report(name,name+'225',count)
assert sum(reports.values())==20
print(len(expected.splitlines()),"files matched. 20 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('bounds','signs','selftest','star','resolution'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled225-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in reports:
            run(['lean','-j4','-DwarningAsError=true','-o',str(Path(tmp)/(name+'.olean')),name+'.lean'],name+'-log.txt')

if opt.browser:
    from playwright.sync_api import sync_playwright
    from math import sqrt,prod
    def double(h,w):
        # A separate midpoint quadrature of the two finite windows.
        from math import cos,pi
        e=sqrt(1+h*h)
        a,b,c=e**-3,(e-h)**2/e,(e+h)**2/e
        u,v=0.,0.
        dirs=[cos(2*pi*j/80)**2 for j in range(80)]
        for i in range(256):
            z=(1-(i+.5)/256*(1-sqrt(1-w*w)))**2
            for t in dirs:
                u+=(b*z+(1-z)*(a*t+c*(1-t)))**(-1.5)
                v+=(c*z+(1-z)*(a*t+b*(1-t)))**(-1.5)
        return (u/v)**2
    trials=[(0,1),(75,10),(24,19),(110,30)]
    targets=[double(h/100,w/100) for h,w in trials]
    with sync_playwright() as pl:
        browser=pl.chromium.launch(executable_path=str(Path(opt.browser).resolve()),headless=True)
        for width in (320,390,800,1280):
            page=browser.new_page(viewport={'width':width,'height':950})
            errors=[]
            page.on('pageerror',lambda e: errors.append(str(e)))
            page.goto((root/'index.html').as_uri())
            def slider(id,v):
                page.locator('#'+id).evaluate("(el,v)=>{el.value=v;el.dispatchEvent(new Event('input'))}",v)
            def fit():
                assert page.evaluate('document.documentElement.scrollWidth')<=width
                assert page.locator('#stage svg').count()==2
            for title in ('lorentz','product'):
                page.locator('#'+title).click()
                for (h,w),ratio in zip(trials,targets):
                    slider('h',h)
                    slider('sine',w)
                    got=float(page.locator('#ratio').get_attribute('data-raw'))
                    ref=ratio if title=='product' else 1.
                    assert abs(got/ref-1)<.0001,(h,w,got,ref)
                    assert abs(float(page.locator('#energy').inner_text())-sqrt(1+h*h/10000))<.000051
                    fit()
            page.locator('#reset').click()
            assert page.locator('#ratio').inner_text()=='3593.88'
            for action in ('p','x','z','q','x','clear'):
                page.locator('#'+action).click()
                vals=list(map(int,page.locator('td').all_inner_texts()))
                assert prod(vals)==-3
                assert action!='clear' or vals==[-3,1,1,1]
                fit()
            assert not errors,errors
            print('Browser passed',width,'px, both laws, cap quadrature, sign flips and reset.')
            page.close()
        browser.close()
print('R225 replay complete.')
