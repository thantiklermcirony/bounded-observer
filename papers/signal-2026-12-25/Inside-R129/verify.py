"""R129 offline replay. No access to earlier working directories is needed."""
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
lean_report('Edge/Edge', 'Edge', 21)
lean_report('Rival/Rival', 'Rival', 21)
lean_report('Meter/Meter', 'Meter', 10)
lean_report('Readout/Readout', 'Readout', 11)
lean_report('Clock/Clock', 'Clock', 6)
lean_report('Cube/Cube', 'Cube', 18)
lean_report('Intent/Intent', 'Intent', 9)
print(len(expected.splitlines()),"files matched. 96 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('Edge/check', 'Rival/check', 'Meter/bounds', 'Readout/check', 'Clock/check', 'Cube/check', 'Intent/check'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')
if opt.lean:
    for name in ('Edge/Edge', 'Rival/Rival', 'Meter/Meter', 'Readout/Readout', 'Clock/Clock', 'Cube/Cube', 'Intent/Intent'):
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


            for mode,limit in [('gap',7),('edge',6)]:
                page.click('#'+mode)
                for n in range(1,8):
                    page.locator('#samples').fill(str(n))
                    ok()
                    assert value('outcome')==f'{n/8:.3f}'
                    assert ('identified' in value('factual'))==(n>=limit)
            for idx,key in enumerate(('none','one','two','all')):
                page.click('#'+key)
                ok()
                assert value('ratio')==f'{(1+idx)**(-.5):.6f}'
                assert page.locator('#answer').is_visible()==(idx==3)
            for m in (0,25,50,80,90):
                page.locator('#loss').fill(str(m))
                ok()
                assert value('apparent')==f'{.5/(1-m/100):.2f}'
            for key,expected_text in [('right','+50.0 points'),('left','−16.7 points')]:
                page.click('#'+key)
                ok()
                assert value('effect')==expected_text
            links(root)
            page.close()
        browser.close()
        print('Four widths, 14 spectral states, four settings, five common losses, two goal tables and links passed.')
print('PASS')
