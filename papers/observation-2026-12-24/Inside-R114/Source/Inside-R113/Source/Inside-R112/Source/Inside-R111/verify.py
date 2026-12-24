"""R111 offline replay. No access to earlier working directories is needed."""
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
assert ['BO111.'+k for k in re.findall('(?m)^theorem (\\w+)',src)]==names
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
    for name in ('Weak','Transfer','Inverse','Across','Nonlinear'):
        run([sys.executable,'-B',name+'/check.py'],name+'/results.txt')
    for name in ('Meter/loaded','Meter/meter','Meter/replay'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')
if opt.lean:run(['lean','-j4','-DwarningAsError=true','Bridge.lean'],'Bridge-log.txt')
if opt.browser:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pl:
        browser=pl.chromium.launch(executable_path=opt.browser,headless=True)
        for w in (320,390,768,1200):
            page=browser.new_page(viewport={'width':w,'height':970},device_scale_factor=.75)
            errs=[]
            page.on('pageerror',lambda e:errs.append(str(e)))
            page.goto((root/'index.html').as_uri())
            def value(name):return page.locator('#'+name).inner_text()
            def ok():
                assert not errs,errs
                assert page.evaluate('document.documentElement.scrollWidth')<=w
            ok()
            # Solve distance and proper-time integrals by adaptive quadrature,
            # independently of the page's fixed midpoint samples.
            from math import exp,sqrt
            from scipy.integrate import quad
            from scipy.optimize import brentq
            from functools import lru_cache
            def L(t):return 2*sqrt(t/3)*exp(3*(t*t-9)/40+(t-3)/64)
            def tau(t):return quad(L,3,t)[0]
            @lru_cache(maxsize=None)
            def numbers(eta,D,across):
                def c(t):return sqrt(L(t)**2/t-eta/(t*t*L(t)**2)) if across else 1.
                d=D if across else D*sqrt(3)/2
                t=brentq(lambda x:quad(c,3,x)[0]-d,3,3.27)
                return tau(t)
            for mode in ('along','across'):
                page.click('#'+mode)
                for eta in (0,1,4.5,10,12):
                    page.locator('#eta').fill(str(eta))
                    for d in (2895,2900,2905):
                        page.locator('#distance').fill(str(d))
                        t0,t1=(numbers(k,d/10000,mode=='across') for k in (0,eta))
                        for t in (400,520,532,541,550,588):
                            page.locator('#clock').fill(str(t))
                            for key,target in [('t0',t0),('t1',t1),('gap',t1-t0)]:
                                assert abs(float(value(key))-target)<.0000051,(key,value(key),target)
                            verdict='Neither has arrived' if t/1000<t0 else (
                               'Only the original has arrived' if t/1000<t1 else 'Both have arrived')
                            assert value('answer')==verdict,(w,eta,d,t,value('answer'),verdict)
                            if mode=='across' and eta>=10 and 532<=t<=550:
                                assert 'one third' in value('signal')
                            ok()
            for btn,t in [('before','0.455'),('after','0.588'),('reset','0.541')]:
                page.click('#'+btn)
                assert value('tv')==t
                ok()
            assert value('ev')=='12.0' and value('dv')=='0.2900'
            assert value('answer')=='Only the original has arrived'
            for f in page.locator('a').evaluate_all("links=>links.map(x=>x.getAttribute('href'))"):
                assert (root/f).is_file()
            page.close()
        browser.close()
        print('4 widths, 720 settings, independent arrival integrals, controls and local links passed.')
print('PASS')
