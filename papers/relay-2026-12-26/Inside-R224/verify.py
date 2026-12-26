"""R224 offline replay. Lean mode requires the pinned Mathlib environment."""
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
reports={'Line':2,'Order':11}
for name,count in reports.items():lean_report(name,name+'224',count)
assert sum(reports.values())==13
print(len(expected.splitlines()),"files matched. 13 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('current','finite','lattice','leak'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled224-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in reports:
            run(['lean','-j4','-DwarningAsError=true','-o',str(Path(tmp)/(name+'.olean')),name+'.lean'],name+'-log.txt')

if opt.browser:
    from playwright.sync_api import sync_playwright
    from math import pi,log,sqrt
    with sync_playwright() as pl:
        browser=pl.chromium.launch(executable_path=str(Path(opt.browser).resolve()),headless=True)
        for width in (320,390,800,1280):
            page=browser.new_page(viewport={'width':width,'height':950})
            errors=[]
            page.on('pageerror',lambda e: errors.append(str(e)))
            page.goto((root/'index.html').as_uri())
            for title,sign in (('one',-1),('two',0),('three',1)):
                page.locator('#'+title).click()
                for x in (-4000,-2000,-1398):
                    page.locator('#radius').evaluate("(el,v)=>{el.value=v;el.dispatchEvent(new Event('input'))}",x)
                    val,lo,hi=page.evaluate('x=>calc(x/1000)',x)
                    assert page.locator('#'+title).get_attribute('aria-pressed')=='true'
                    assert len(page.locator('#plot polyline').all())==1
                    assert abs(float(page.locator('#value').inner_text())-val)<5.1e-5
                    assert lo<=val<=hi and (sign*val>0 if sign else val==0)
                    r=10**(x/1000)
                    mid=sign*(pi/2*(log(r)+4*.5772156649015329)**2+pi**3/6)
                    assert abs((lo+hi)/2-mid)<1e-11
                    assert abs(hi-lo-abs(sign)*16*pi*sqrt(r))<1e-11
                    if x!=-1398:
                        assert abs(val-sign*{-4000:79.965549074,-2000:12.714095741}[x])<1e-8
                    assert page.evaluate('document.documentElement.scrollWidth')<=width
            assert not errors,errors
            print('Browser passed',width,'px, three orientations and three magnitudes.')
            page.close()
        browser.close()
print('R224 replay complete.')
