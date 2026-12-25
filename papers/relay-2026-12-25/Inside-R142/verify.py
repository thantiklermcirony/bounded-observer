"""R142 offline replay. No access to earlier working directories is needed."""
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
lean_report('Trace/RouteTest', 'RouteTest', 5)
lean_report('Probe/ReadingCost', 'ReadingCost', 8)
lean_report('Probe/RayRead', 'RayRead', 4)
print(len(expected.splitlines()),"files matched. 17 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('Relay/check', 'Readers/check', 'Trace/check', 'Trace/sample', 'Probe/check', 'Probe/rays', 'Evidence/check'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')
if opt.lean:
    for name in ('Trace/RouteTest', 'Probe/ReadingCost', 'Probe/RayRead'):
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


            for m,p,avg,g in [('plain','100.00%','37.50%',50),('flip','50.00%','18.75%',100),
                               ('shift','44.34%','25.00%',100),('minus','0.00%','0.00%',50)]:
                page.click('#'+m)
                page.locator('#clock').fill('100')
                assert (value('ready'),value('avg'),value('guess'))==(p,avg,str(g)+'.00%')
                for i in (0,101,244,400):
                    page.locator('#clock').fill(str(i))
                    parts=[float(value(item).split()[-1][:-1]) for item in ('both','one','none')]
                    assert abs(sum(parts)-100)<.016
                    if not i:assert parts==[0,0,100]
                    if m=='minus':assert parts[0]==0
                    ok()
            for a,b,drive,guess in [(0,0,1.324,50),(90,90,1.488,100),(90,0,1.512,100),(0,180,1.7,50),
                                    (30,-43,None,75),(30,72,None,75)]:
                page.locator('#angle').fill(str(a))
                page.locator('#phase').fill(str(b))
                assert float(value('error'))<=.00001532
                import math
                V=math.sin(math.radians(a))**2
                assert (161/225)*V-.000001<=float(value('twoScore'))<=(289/225)*V+.000001
                assert (32/289)*V-.000001<=float(value('threeScore'))<=(32/225)*V+.000001
                assert value('order')==str(guess)+'.00%'
                assert page.locator('#settings div').count()==6
                if drive:assert float(page.locator('#settings div').first.text_content()[:5])==drive
                ok()
            page.close()
        browser.close()
        print('Four widths. All markers, timed probabilities and six-phase scans passed.')
print('PASS')
