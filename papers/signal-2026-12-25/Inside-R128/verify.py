"""R128 offline replay. No access to earlier working directories is needed."""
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
lean_report('Cell/Stationary', 'Stationary', 12)
lean_report('Ladder/Ladder', 'Ladder', 17)
lean_report('Scale/Scale', 'Scale', 14)
lean_report('Recall/Recall', 'Recall', 9)
lean_report('Offer/Choice', 'Choice128', 9)
lean_report('Test/Triangle', 'Triangle', 5)
print(len(expected.splitlines()),"files matched. 66 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('Cell/bounds', 'Ladder/check', 'Scale/check', 'Test/bridge', 'Test/triangle', 'Recall/check', 'Offer/check', 'Offer/choice'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')
if opt.lean:
    for name in ('Cell/Stationary', 'Ladder/Ladder', 'Scale/Scale', 'Recall/Recall', 'Offer/Choice', 'Test/Triangle'):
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


            def check(field,cases):
                for key,want in cases:
                    page.click('#'+key)
                    assert value(field)==want,(key,value(field),want)
                    ok()
            check('outcome',[('push','60.0%'),('quiet','60.0%'),('both','90.0%')])
            for x,y in [(0,0),(100,100),(17,59),(53,78)]:
                page.locator('#change').fill(str(x))
                page.locator('#stay').fill(str(y))
                assert value('outcome')==f'{(x+y)/2:.1f}%'
                ok()
            check('score',[('agree','86.0%'),('ignore','82.0%'),('split','84.4%')])
            check('phase',[('first','Hidden')])
            assert page.locator('#lamps title').count()==36
            check('phase',[('actual','0.230940')])
            saved=page.locator('#lamps title').all_text_contents()
            assert len(saved)==45
            check('phase',[('failure','0.243000')])
            changed=page.locator('#lamps title').all_text_contents()
            assert changed[:36]==saved[:36] and changed[36:]!=saved[36:]
            check('phase',[('fake','0.230940')])
            assert page.locator('#lamps title').all_text_contents()==saved
            links(root)
            page.close()
        browser.close()
        print('Four widths. Task directions, three hidden tables, held-out lamps, imitation and links passed.')
print('PASS')
