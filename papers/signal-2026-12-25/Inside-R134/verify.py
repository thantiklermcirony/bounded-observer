"""R134 offline replay. No access to earlier working directories is needed."""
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
lean_report('Mirror/Mirror', 'Mirror', 19)
lean_report('Recoil/Recoil', 'Recoil', 7)
lean_report('Choice/Choice', 'Choice', 7)
print(len(expected.splitlines()),"files matched. 33 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('Choice/check', 'Choice/oracle', 'Device/check', 'Directions/check', 'Forward/check', 'Mirror/check', 'Recoil/check', 'Electron/check'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')
if opt.lean:
    for name in ('Mirror/Mirror', 'Recoil/Recoil', 'Choice/Choice'):
        run(['lean','-j4','-DwarningAsError=true',name+'.lean'],name+'-log.txt')
def check_choice(page):
    def out(k):return page.locator('#'+k).text_content()
    def verify(a,b,s):
        n=max(0,a+b-100) if s else min(a,b)
        assert [int(out(i)) for i in ('both','onlyOffer','onlyQuiet','neither')]==[n,a-n,b-n,100-a-b+n]
        assert out('lift').split()[0]==str(min(a,b)-n)
        assert page.locator('#outcomes i').count()==100
    assert page.locator('#splitChoice').text_content()=='Least overlap'
    assert page.evaluate("new Set([...document.querySelectorAll('[id]')].map(e=>e.id)).size===document.querySelectorAll('[id]').length")
    verify(50,50,False)
    page.click('#splitChoice')
    verify(50,50,True)
    page.click('#highRates')
    verify(95,94,True)
    for s in [False,True]:
        page.click('#splitChoice' if s else '#nested')
        for a,b in [(0,100),(0,0),(23,72),(100,100),(100,32),(87,44),(1,50)]:
            page.locator('#offerRate').fill(str(a))
            page.locator('#quietRate').fill(str(b))
            verify(a,b,s)
    page.click('#resetChoice')
    verify(50,50,False)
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


            from math import sqrt
            for i in (0,1,2):
                page.select_option('#model',index=i)
                for k in (0,5,40,80,100):
                    page.locator('#kick').fill(str(k))
                    m=1.25 if i==1 else 1
                    l=.1 if i==2 else 0
                    a,b=0,0
                    for t in [k/100,-k/200,-k/200]:
                        e=sqrt(m*m+t*t+l*t**4)
                        a+=(t+2*l*t**3)/e
                        b+=(t+2*l*t**3)/(m-l*t**4)
                    assert abs(a-float(value('lab')))<.00000051
                    assert abs(b-float(value('own')))<.00000051
                    assert page.locator('#marks circle').count()==3
                    ok()
            for k in (-50,-1,0,25,50):
                page.locator('#offset').fill(str(k))
                assert abs(float(value('five'))-float(value('four'))-k/100)<.000001
                assert float(value('gap'))==k/100
                ok()
            page.click('#clear')
            assert float(value('gap'))==0
            page.click('#restore')
            assert float(value('gap'))==.25
            page.goto((root/'Choice/index.html').as_uri())
            links(root/'Choice')
            check_choice(page)
            ok()
            page.close()
        browser.close()
        print('Four widths, moving clocks, stock comparison, IDA choices and local links passed.')
print('PASS')
