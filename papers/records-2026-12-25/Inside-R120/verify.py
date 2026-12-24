"""R119 offline replay. No access to earlier working directories is needed."""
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
lean_report('Meter/Meter', 'Meter', 9)
lean_report('Meter/Harmonic', 'Harmonic', 7)
lean_report('Record/Clock', 'RecordClock', 10)
lean_report('Bridge/Link', 'GeometryRead', 8)
lean_report('Finite/Finite', 'FinitePulse', 7)
lean_report('Inverse/Load', 'Load', 5)
print(len(expected.splitlines()),"files matched. 46 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('Meter/check', 'Meter/bounds', 'Record/check', 'Record/sweep', 'Finite/check', 'Inverse/check', 'Bridge/check', 'Bridge/local', 'Bridge/dual'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')
if opt.lean:
    for name in ('Meter/Meter', 'Meter/Harmonic', 'Record/Clock', 'Bridge/Link', 'Finite/Finite', 'Inverse/Load'):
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


            assert value('growth')=='7.39×' and value('second')=='20.0112%'
            assert value('first')=='0.0004%' and '20.01' in value('outcome')
            assert len(page.locator('#grid button').all())==36
            for f in ['before','after','test']:
                page.click('#'+f)
                ok()
            for v,want in [('120','3.32×'),('300','20.09×')]:
                page.locator('#time').fill(v)
                assert value('growth')==want
                ok()
            for f,want in [('same','0.0%'),('half','50.0%'),('cross','100.0%')]:
                page.click('#'+f)
                assert value('area')==want
                ok()
            for n in [1,6,35,2]:
                page.click('#n'+str(n))
                assert value('reflect')==('32.670%' if n==2 else '0.000%')
                ok()
            assert page.locator('#grid .ok').all_text_contents()==['1','6','35']
            links(root)
            page.close()
        browser.close()
        print('Four widths, volume, pressure direction, harmonics and local links passed.')
print('PASS')
