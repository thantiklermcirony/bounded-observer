"""R123 offline replay. No access to earlier working directories is needed."""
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
lean_report('Crossing/Transit', 'Transit', 29)
lean_report('Crossing/Memory', 'Memory', 17)
lean_report('Crossing/Storage', 'Storage', 21)
lean_report('Control/Control', 'Control', 13)
lean_report('Deposit/Deposit', 'Deposit', 12)
lean_report('Recoil/Recoil', 'Recoil', 13)
print(len(expected.splitlines()),"files matched. 105 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('Crossing/check', 'Crossing/history', 'Crossing/memory', 'Crossing/modes', 'Crossing/storage', 'Crossing/threshold', 'Control/check', 'Deposit/check', 'Recoil/check'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')
if opt.lean:
    for name in ('Crossing/Transit', 'Crossing/Memory', 'Crossing/Storage', 'Control/Control', 'Deposit/Deposit', 'Recoil/Recoil'):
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


            for key,goal,sep in [('early','Same preparation','0'),('mid','Different arrival states','0.0013811'),('end','Same final state','0')]:
                page.click('#'+key)
                assert value('outcome')==goal and value('sep')==sep
                ok()
            for key,goal in [('one','> 99.99999999996%'),('many','> 99.99922%'),('blind','50%')]:
                page.click('#'+key)
                assert value('collect')==goal
                ok()
            for key,goal in [('preserve','50.0%'),('partial','78.8%'),('full','98.0%')]:
                page.click('#'+key)
                assert value('read')==goal
                ok()
            for key,goal in [('none','< 50.018%'),('less','< 89.9996%'),('more','> 90.0001%'),('fine','≈ 98.08%')]:
                page.click('#'+key)
                assert value('chance')==goal
                ok()
            page.locator('#budget').fill('25')
            assert value('read')=='91.6%'
            ok()
            links(root)
            page.close()
        browser.close()
        print('Four widths, three history stops, three witness tests, four resolutions, four budgets and local links passed.')
print('PASS')
