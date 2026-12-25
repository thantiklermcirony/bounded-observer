"""R135 offline replay. No access to earlier working directories is needed."""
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
lean_report('Frame/Frame', 'Frame', 21)
lean_report('Ledger/Ledger', 'Ledger', 6)
lean_report('Beams/Beams', 'Beams', 16)
print(len(expected.splitlines()),"files matched. 43 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('Frame/check', 'Frame/witness', 'Ledger/check', 'Beams/check', 'Ticks/check', 'Charge/check', 'Evidence/check', 'Evidence/scale'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')
if opt.lean:
    for name in ('Frame/Frame', 'Ledger/Ledger', 'Beams/Beams'):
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


            real=2+546455143/777210326.98+546474960.7/384225534.98
            for button,amount in [('real',real),('flat',4),('large',5.6)]:
                page.click('#'+button)
                assert abs(float(value('ratio'))-amount)<0.000006
                for f in (0,1,1.5,1.55,2,17,20):
                    page.locator('#noise').fill(str(f))
                    assert ('exclude' in value('verdict'))==(amount*(100-f)>4*(100+f))
                    ok()
            for frac in (0,3.14,21.27,50):
                page.locator('#amount').fill(str(frac))
                assert abs(float(value('ratio'))-4*(1+frac/100))<.000006
                ok()
            for code,m in [('binding',19),('none',20)]:
                page.click('#'+code)
                for law in ['rest','inertia']:
                    page.select_option('#field',value=law)
                    for d in (-2,-1,0,.25,1,2):
                        page.locator('#shift').fill(str(d))
                        da,db=1+d/10,1+d*2/m
                        ref=200*abs(da-db)/(da+db) if law=='rest' else 0
                        assert abs(float(value('eta')[:-1])-ref)<.000006
                        assert int(value('mass'))==m
                        ok()
            page.close()
        browser.close()
        print('Four widths, division of costs, finite precision, offset and binding controls passed.')
print('PASS')
