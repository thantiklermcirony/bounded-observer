"""R108 offline replay. No access to earlier working directories is needed."""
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
assert len(log)==len(names)==28
assert ['BO108.'+k for k in re.findall('(?m)^theorem (\\w+)',src)]==names
for line,n in zip(log,names):
    assert line.startswith("'"+n+"' ")
    if line.endswith('does not depend on any axioms'):continue
    deps=line.split('depends on axioms: [')[1].rstrip(']').split(', ')
    assert set(deps)<={'propext','Classical.choice','Quot.sound'}
print(len(expected.splitlines()),'files matched. 28 saved dependency reports. Local Markdown links checked.',flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('Field','Return','Gravity','Joint','Journey'):
        run([sys.executable,'-B',name+'/check.py'],name+'/results.txt')
    for name in ('Joint/order','Journey/mirror'):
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
            import math
            for j in (-300,-150,-90,0,90,125,150,300):
                page.locator('#w').fill(str(j))
                for spacing in (200,250,300):
                    page.locator('#v').fill(str(spacing))
                    for ratio in (100,144,145,200,500):
                        page.locator('#k').fill(str(ratio))
                        t=j/100
                        r=ratio/100
                        v=spacing/100
                        y=[math.log(1+(t+i*v)**2)/6 for i in (-1,0,1)]
                        lo,hi=sorted([y[0],y[2]])
                        e=math.log(1.001)
                        m=y[1]
                        scale=[math.exp(a-y[0]) for a in y]
                        for i,s in enumerate(scale):
                            assert abs(float(value('x'+str(i)))-s)<.00000501
                        d=min((y[0]*u+y[2])/(1+u)-m for u in [r,1/r])
                        assert value('answer')==('No fit' if d>2*e else 'A fit exists')
                        assert value('ord')==('Excluded' if lo-m>2*e else 'Within limit')
                        fac=math.exp(max(0,d)/2)
                        assert abs(float(value('fac')[:-1])-fac)<.000000501
                        if m-lo+2*e<=0:assert value('critical')=='None'
                        else:
                            crit=max(1,(hi-m-2*e)/(m-lo+2*e))
                            assert abs(float(value('critical')[:-1])-crit)<.00000501
                        score=((1+scale[2]**3)/(2*scale[1]**3))**2
                        assert score>1.06 and abs(float(value('score'))-score)<.00000501
                        ok()
            for case,want in [('dip','No fit'),('fits','A fit exists'),('edge','No fit'),('reset','No fit')]:
                page.click('#'+case)
                assert value('answer')==want
                ok()
            assert value('critical')=='1.44015×'
            for f in page.locator('a').evaluate_all("links=>links.map(x=>x.getAttribute('href'))"):
                assert (root/f).is_file()
            page.close()
        b.close()
        print('4 widths, 480 settings, presets, resets and local links passed.')
print('PASS')
