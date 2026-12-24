"""R115 offline replay. No access to earlier working directories is needed."""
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
assert len(log)==len(names)==14
assert ['BO115.'+k for k in re.findall('(?m)^theorem (\\w+)',src)]==names
for line,n in zip(log,names):
    assert line.startswith("'"+n+"' ")
    if line.endswith('does not depend on any axioms'):continue
    deps=line.split('depends on axioms: [')[1].rstrip(']').split(', ')
    assert set(deps)<={'propext','Classical.choice','Quot.sound'}
print(len(expected.splitlines()),'files matched. 14 saved dependency reports. Local Markdown links checked.',flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('Mask','Instrument','Finite','Shear','Twins','Flux','Elastic','Law'):
        run([sys.executable,'-B',name+'/check.py'],name+('/check.txt' if name in ('Elastic','Law') else '/results.txt'))
    for name in ('Weak/bounds','Weak/drive'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')
    run([sys.executable,'-B','Source/Inside-R114/Source/Inside-R113/Read/check.py'],'Source/Inside-R114/Source/Inside-R113/Read/results.txt')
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
            assert value('naive')=='3.31563' and value('fit')=='6.00000'
            for eta,mass in [(4,0),(4,.5),(6,.5),(6.7,.21),(9,0),(9,.5)]:
                page.locator('#eta').fill(str(eta))
                page.locator('#mass').fill(str(mass))
                assert abs(float(value('fit'))-eta)<1e-5
                assert abs(float(value('fittedM'))-mass)<1e-5
                assert value('errB').startswith('below')
                assert (value('errA').startswith('below'))==(mass==0)
                ok()
            page.click('#zero')
            assert value('naive')==value('fit')
            page.click('#reset')
            assert value('naive')=='3.31563'
            for key in ['left','right','middle']:
                page.click('#'+key)
                assert value('prediction').startswith('Both' if key!='middle' else 'The constant')
                ok()
            page.locator('summary').click()
            ok()
            if w==1200:
                assert page.evaluate("""() => {
                   for(let i=0;i<=50;i++)for(let j=0;j<=50;j+=5){
                     const e=4+i/10,m=j/100,[q,x,y,a,b]=integrate(e,m);
                     if(!(Math.abs(x-e)<1e-5 && Math.abs(y-m)<1e-5 && b<1e-7 && a<.3))return false;
                   }
                   return true;
                }""")
            page.close()
        browser.close()
        print('Four widths, both experiments, slider endpoints, 561 numerical comparisons and links passed.')
print('PASS')
