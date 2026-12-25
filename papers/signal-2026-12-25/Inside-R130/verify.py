"""R130 offline replay. No access to earlier working directories is needed."""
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
lean_report('Probe/Turn', 'Turn', 9)
lean_report('Probe/Count', 'Count', 7)
lean_report('Point/Point', 'Point', 12)
lean_report('Interior/Interior', 'Interior', 24)
lean_report('Ports/Ports', 'Ports', 10)
lean_report('Receipt/Receipt', 'Receipt', 7)
print(len(expected.splitlines()),"files matched. 69 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('Probe/check', 'Probe/even', 'Probe/predict', 'Interior/check', 'Point/check', 'Ports/check', 'Receipt/check'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')
if opt.lean:
    for name in ('Probe/Turn', 'Probe/Count', 'Point/Point', 'Interior/Interior', 'Ports/Ports', 'Receipt/Receipt'):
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


            for key,n in [('start',0),('next',100)]:
                page.click('#'+key)
                assert value('percent')==str(n)+'%'
                assert float(page.locator('#down').get_attribute('cy'))==181-.8*n
                ok()
            for key in ('ratio','energy'):
                page.click('#'+key)
                for i,count in enumerate((2,2,3,3,4,4,5,5,5)):
                    page.locator('#precision').fill(str(i))
                    assert value('outcome')==str(count)
                    assert page.locator('#dots .on').count()==count
                    ok()
            for key,x in [('n3','177.'),('n5','187.'),('n7','188.')]:
                page.click('#'+key)
                assert value('bracket').startswith(x)
                for show in (True,False):
                    page.click('#reveal')
                    assert page.locator('#truth').is_visible()==show
                    ok()
            for key,c in [('cheap',25),('peak',40),('dear',55)]:
                page.click('#'+key)
                assert value('price')==f'{c/100:.2f}'
            for c in [0,9,10,11,25,39,40,41,55,69,70,71,100]:
                page.locator('#cost').fill(str(c))
                assert value('gain')==f'{max(0,min(c-10,70-c))/200:.3f}'
                assert value('late')==('100%' if c<40 else '0%')
                assert value('early')==('100%' if c<10 else '50%' if c<70 else '0%')
                ok()
            links(root)
            page.close()
        browser.close()
        print('Four widths, two return positions, 18 precision settings, three forecasts with reveal, 13 IDA costs, presets and local links passed.')
print('PASS')
