"""R107 offline replay. No access to earlier working directories is needed."""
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
    for name in ('Reader','Ages','Calibration','Clock','Loading','Vacuum'):
        run([sys.executable,'-B',name+'/check.py'],name+'/results.txt')
    for name in ('matter','envelope'):
        run([sys.executable,'-B','Reader/'+name+'.py'],'Reader/'+name+'.txt')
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
            import math
            for turn in (False,True):
                page.click('#b' if turn else '#e')
                for shift in ((-30,-15,0,15,30) if turn else (0,)):
                    if turn:page.locator('#epoch').fill(str(shift))
                    for step in ((20,25,30) if turn else (10,20,30,40)):
                        page.locator('#step').fill(str(step))
                        for bias in (-50,-3,0,3,50):
                            page.locator('#bias').fill(str(bias))
                            middle=shift/10; v=step/10; e=bias/1000
                            z=[math.sqrt((1+(middle+v*(i-1))**2)/(1+(middle-v)**2)) if turn else 1+i*v for i in range(3)]
                            z[1]/=(1+e)**1.5
                            q=((z[0]+z[2])/(2*z[1]))**2
                            r=((z[0]*z[2])/z[1]**2)**(2/3)
                            for k,expected in [('q',q),('r',r),('fac',max(1,r**.25))]:
                                assert abs(float(value(k).rstrip('×'))-expected)<.00000501
                            assert value('answer')==('Turning' if q>1.03 else 'Steady growth')
                            assert value('flag')==('Flag raised' if r>1.02 else 'No flag')
                            if abs(bias)<=3:
                                assert (q>1.03)==turn
                                assert value('note').startswith('Inside')
                            else:assert value('note').startswith('Outside')
                            ok()
            page.click('#reset')
            assert page.locator('#b').get_attribute('aria-pressed')=='true'
            assert value('w')=='0.0' and value('v')=='2.0' and value('q')=='5.00000'
            for f in page.locator('a').evaluate_all("links=>links.map(x=>x.getAttribute('href'))"):
                assert (root/f).is_file()
            page.close()
        b.close()
        print('4 widths, 380 settings, resets and local links passed.')
print('PASS')
