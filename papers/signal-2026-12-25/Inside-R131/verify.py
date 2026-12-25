"""R131 offline replay. No access to earlier working directories is needed."""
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
lean_report('Law/Sign', 'Sign', 7)
lean_report('Law/Power', 'Power', 8)
lean_report('Echo/Echo', 'Echo', 9)
lean_report('Gate/Gate', 'Gate', 10)
lean_report('Flow/Flow', 'Flow', 11)
lean_report('Blind/Blind', 'Blind', 15)
print(len(expected.splitlines()),"files matched. 60 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('Law/check', 'Law/power', 'Echo/bounds', 'Echo/join', 'Gate/check', 'Flow/check', 'Flow/clock', 'Blind/check'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')
if opt.lean:
    for name in ('Law/Sign', 'Law/Power', 'Echo/Echo', 'Gate/Gate', 'Flow/Flow', 'Blind/Blind'):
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
                    if f.startswith('#'):
                        assert page.locator(f).count()==1
                        continue
                    dest=(here/f).resolve()
                    assert dest.is_file() and dest.is_relative_to(root)
            links(root)


            for i in range(1,9):
                page.locator('#step').fill(str(i))
                assert value('stage')==f'{i} of 8'
                assert value('width')=='W / '+str(2*3**(i-1))
                assert abs(float(value('outcome'))-14.99239512)<1/(16*3**i)
                ok()
            page.click('#first')
            assert value('stage')=='1 of 8'
            page.click('#last')
            assert value('stage')=='8 of 8'
            for v in (0,50,80,85,100,150):
                page.locator('#drift').fill(str(v))
                e=v/10000
                f=2*((1-e)/(1+e))**2
                assert value('floor')==f'{f:.5f}'
                assert ('inconclusive' in value('test'))==(f<=1.93335)
                ok()
            for k,n in enumerate([5,9,17,33,65]):
                page.locator('#sizes button').nth(k).click()
                assert (float(value('lower'))>2)==(n==65)
                assert ('10/21' in value('range'))==(n==65)
                ok()
            for v in (0,.1,.5,1,2,3,5,7.9,10):
                page.locator('#load').fill(str(v))
                assert value('square')==value('mixture')==f'{(1+v)**(-.5):.6f}'
                assert value('plain')==f'{1/(1+v):.6f}'
                ok()
            links(root)
            page.close()
        browser.close()
        print('Four widths, eight refinements, six bias tolerances, five grids, nine hidden mixtures, all local links passed.')
print('PASS')
