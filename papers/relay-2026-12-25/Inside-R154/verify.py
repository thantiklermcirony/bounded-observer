"""R154 offline replay. No access to earlier working directories is needed."""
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
lean_report('Pair', 'Pair', 26)
print(len(expected.splitlines()),"files matched. 26 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('check', 'contact', 'evidence', 'six'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')
if opt.lean:
    for name in ('Pair',):
        run(['lean','-j4','-DwarningAsError=true',name+'.lean'],name+'-log.txt')
if opt.browser:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pl:
        browser=pl.chromium.launch(executable_path=opt.browser,headless=True)
        for w in (320,390,768,1200):
            page=browser.new_page(viewport={'width':w,'height':970},device_scale_factor=.75)
            errs=[]
            page.on('pageerror',lambda e:errs.append(str(e)))
            page.goto((root/'index.html').as_uri())
            def value(name):return page.locator('#'+name).text_content()
            def ok():
                assert not errs,errs
                assert page.evaluate('document.documentElement.scrollWidth')<=w
            ok()
            def links(here):
                for f in page.locator('a').evaluate_all("links=>links.map(x=>x.getAttribute('href'))"):
                    dest=(here/f).resolve()
                    assert dest.is_file() and dest.is_relative_to(root)
            links(root)


            from math import sqrt,hypot
            samples=page.evaluate('''()=>{
              const by=s=>document.getElementById(s),click=s=>by(s).click(),val=s=>Number(by(s).textContent);
              function set(s,i){by(s).value=i;by(s).dispatchEvent(new Event('input'))}
              let data=[];
              for(let m of ['taxi','quadratic'])for(let d of ['line','angle']){
                click(m);click(d);
                for(let i=-20;i<=20;i++){set('h',i);data.push([m,d,i,val('surplus')])}
              }
              for(let m of ['plain','rival']){
                click(m);for(let i=0;i<=60;i++){set('p',i);data.push([m,i,val('total'),val('shift'),val('extra')])}
              }
              return data
            }''')
            assert len(samples)==286
            for m,d,i,z in samples[:164]:
                j=int(d=='angle')
                norm=(lambda x,y:abs(x)+abs(y)) if m=='taxi' else hypot
                a,b=norm(1,j),2
                s=sqrt((a+b)**2-norm(-1,j)**2)
                h=i/60
                target=((1+h)*a+(1-h)*b)/s-hypot(1,norm(3*h-1,j*(1+h))/s)
                assert abs(target-z)<5.01e-7
            def energy(k,s):
                # Solve for rapidity coordinate u=v/sqrt(1-v^2) by bisection.
                a,b=-4.,4.
                for j in range(65):
                    u=(a+b)/2
                    v=u/hypot(1,u)
                    if u+s*v*(1-2*v*v)<k:a=u
                    else:b=u
                return hypot(1,u)+s*v*v*(1-3*v*v)/2
            for m,i,t,z,u in samples[164:]:
                p=i/20
                f=hypot(2,p)
                v=p/f
                s=(1/6 if m=='rival' else 0)
                assert abs(f-t)<5.01e-6 and abs(z-s*v*(1-2*v*v))<5.01e-7
                assert abs(u-2*(energy(p/2,s)+energy(p/2,-s)-f))<5.01e-8
            from six import any_dimension,read as readings,Band,Q
            train=readings(root/'fourteen.csv')
            for ppm in (0,100,500,1000,1500,2000,5000):
                error=Q(ppm,10**6)
                possible=any_dimension({k:Band(d.l*(1-error),d.h*(1+error)) for k,d in train.items()})
                page.locator('#err').fill(str(ppm//100))
                for step in (-10,0,10):
                    page.locator('#bias').fill(str(step))
                    def check_band(tag,a,b):
                        l,h=map(float,value(tag).split(' – '))
                        assert abs(l-float(a))<.00000501 and abs(h-float(b))<.00000501
                    check_band('band',possible.l,possible.h)
                    ctr=Q(369,200)*(1+Q(step,1000))
                    low,high=ctr*(1-error),ctr*(1+error)
                    check_band('observed',low,high)
                    assert value('verdict').startswith('Rejected')==(low>possible.h or high<possible.l)
            ok()
            page.close()
        browser.close()
        print('Four widths, 164 wave comparisons and 122 split tests and 21 predictions per width. PASS')
print('PASS')
