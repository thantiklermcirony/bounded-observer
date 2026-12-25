"""R187 offline replay. Lean mode requires the pinned Mathlib environment."""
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
lean_report('CausalClock','CausalClock',23)
print(len(expected.splitlines()),"files matched. 23 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('phase','read','network','field','horizon','patches'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled187-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in ('CausalClock',):
            run(['lean','-j4','-DwarningAsError=true','-o',str(Path(tmp)/(name+'.olean')),name+'.lean'],name+'-log.txt')
if opt.browser:
    from playwright.sync_api import sync_playwright
    import math, cmath,runpy
    calc=runpy.run_path(str(root/'read.py'))
    # Independent Simpson edges. The display uses Taylor moments.
    J=calc['integrate']
    def check(mode,u,n):
        h=1+u/1e6
        def d(m):
            return 2*(J(m-1,None,1/36,4096)-J(m+1,None,1/36,4096))
        def z(s,r):
            x=h*math.acos(r)
            m=s+math.cos(x)
            g=(2*(J(-1,m,1/36,4096)-J(1,m,1/36,4096))
               if mode=='mean' else d(s) if mode=='square' else d(0)+s*(d(2)-d(-2))/4)
            return math.sin(x)*(cmath.exp(1j*g*h*(1+n*1e-9))+cmath.exp(1j*g*h*(1-n*1e-9)))/2
        p=z(2,0)*z(-2,0)
        q=z(0,0)**2
        return [(abs(p)+abs(q)+abs(p-q))/2,(z(0,1/43)*z(0,-1/43).conjugate()).real,(p*q.conjugate()).real]
    with sync_playwright() as pl:
        browser=pl.chromium.launch(executable_path=opt.browser,headless=True)
        for width in (320,390,768,1200):
            page=browser.new_page(viewport={'width':width,'height':970},device_scale_factor=.75)
            errs=[]
            page.on('pageerror',lambda e:errs.append(str(e)))
            page.goto((root/'index.html').as_uri())
            def value(name):return page.locator('#'+name).text_content()
            def ok():
                assert not errs,errs
                assert page.evaluate('document.documentElement.scrollWidth')<=width
            ok()

            for f in page.locator('a').evaluate_all("links=>links.map(x=>x.getAttribute('href'))"):
                assert (root/f).is_file() and (root/f).resolve().is_relative_to(root)

            assert value('decision')=='Both pass'
            page.click('#mean')
            assert value('decision')=='First only'
            ok()
            page.click('#field')
            assert value('decision')=='Second only'
            page.click('#erase')
            assert value('decision')=='Neither passes'
            page.click('#reset')
            assert value('decision')=='Both pass'
            ok()
            rows=page.evaluate("""()=>{
             const out=[];
             for(const m of ['mean','square','field']){
               mode=m;
               for(const h of [-1000,-700,0,300,1000]){
                for(const n of [0,1000,10000,40000,80453,100000,120000]){
                  el('noise').value=n;el('fixed').value=h;render();
                  out.push([m,h,n,...['R','L','T'].map(k=>+el(k).textContent)]);
                }
               }
             }
             return out;
            }""")
            assert len(rows)==105
            for m,h,n,*v in rows:
                t=check(m,h,n)
                for x,y in zip(t,v):
                    assert abs(x-y)<.0000501,(m,h,n,x,y)
            ok()
            page.close()
        browser.close()
        print('105 cases at each of four widths matched independent quadrature. PASS.')
print('PASS')
