"""R109 offline replay. No access to earlier working directories is needed."""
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
src=read('Bridge.lean')
assert not re.search(r'\b(sorry|axiom|admit|native_decide)\b',src)
log=read('Bridge-log.txt').strip().splitlines()
names=re.findall('(?m)^#print axioms (.*)$',src)
assert len(log)==len(names)==22
assert ['BO109.'+k for k in re.findall('(?m)^theorem (\\w+)',src)]==names
for line,n in zip(log,names):
    assert line.startswith("'"+n+"' ")
    if line.endswith('does not depend on any axioms'):continue
    deps=line.split('depends on axioms: [')[1].rstrip(']').split(', ')
    assert set(deps)<={'propext','Classical.choice','Quot.sound'}
print(len(expected.splitlines()),'files matched. 22 saved dependency reports. Local Markdown links checked.',flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('Seed','Spatial','Return','Stability'):
        run([sys.executable,'-B',name+'/check.py'],name+'/results.txt')
    for name in ('Seed/response','Seed/interval'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')
if opt.lean:run(['lean','-j4','-DwarningAsError=true','Bridge.lean'],'Bridge-log.txt')
if opt.browser:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pl:
        b=pl.chromium.launch(executable_path=opt.browser,headless=True)
        for w in (320,390,768,1200):
            page=b.new_page(viewport={'width':w,'height':970},device_scale_factor=.75)
            errs=[]
            page.on('pageerror',lambda e:errs.append(str(e)))
            page.goto((root/'index.html').as_uri())
            def value(name):return page.locator('#'+name).inner_text()
            def ok():
                assert not errs,errs
                assert page.evaluate('document.documentElement.scrollWidth')<=w
            ok()
            # Different variables from browser: direct polar radius, phi and B.
            import math
            def curve(K):
                m=2000
                h=1/m
                y=[math.log(4),0,0,.5,0]
                seq=[0.]
                def rhs(t,y):
                    f,p,r,v,B=y
                    S,C=(math.sin(r),math.cos(r)) if K>0 else (math.sinh(r),math.cosh(r))
                    u=math.exp(-f)
                    return [p,-p/t-u*(v*v-S*S)/2,v,(p-1/t)*v-S*C,
                            .75*t*(p*p+u*(v*v+S*S))-.25/t]
                def step(z,l):return [a+l*b for a,b in zip(y,z)]
                for i in range(m):
                    t=4+i*h
                    a=rhs(t,y)
                    b=rhs(t+h/2,step(a,h/2))
                    c=rhs(t+h/2,step(b,h/2))
                    d=rhs(t+h,step(c,h))
                    y=step([u+2*v+2*r+s for u,v,r,s in zip(a,b,c,d)],h/6)
                    if (i+1)%20==0:
                        f,p,r,v,B=y
                        S=math.sin(r) if K>0 else math.sinh(r)
                        seq.append(1.5*math.exp(-2*B-f)*S**2)
                return seq
            a,down=curve(-1),curve(1)
            assert .043280786<=a[-1]<=.043280787
            assert .040488333<=down[-1]<=.040488334
            for mode in ('passive','probe'):
                page.click('#'+mode)
                for j in (0,10,30,40,55,75,88,90,95,100):
                    page.locator('#time').fill(str(j))
                    for margin in (0,1,8,10,14,30):
                        page.locator('#eps').fill(str(margin))
                        up,dn=(a[j],down[j]) if mode=='probe' else (0,0)
                        expected=abs(up-dn)
                        for k,f in [('up',up),('down',dn),('width',margin/5000),('gap',expected)]:
                            assert abs(float(value(k))-f)<.0000000501
                        verdict='Same reading' if not expected else (
                          'Yes, separated' if expected>margin/5000 else 'Ranges overlap')
                        assert value('answer')==verdict
                        ok()
            page.click('#reset')
            assert value('answer')=='Yes, separated'
            assert value('tv')=='1.00' and value('ev')=='0.0010'
            for f in page.locator('a').evaluate_all("links=>links.map(x=>x.getAttribute('href'))"):
                assert (root/f).is_file()
            page.close()
        b.close()
        print('4 widths, 480 settings, independent polar solutions, resets and local links passed.')
print('PASS')
