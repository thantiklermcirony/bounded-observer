"""R136 offline replay. No access to earlier working directories is needed."""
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
lean_report('Rest/Rest', 'Rest', 15)
lean_report('Shared/Shared', 'Shared', 9)
lean_report('Packets/Packets', 'Packets', 6)
lean_report('Timing/Timing', 'Timing', 7)
print(len(expected.splitlines()),"files matched. 37 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('Rest/check', 'Shared/check', 'Packets/check', 'Apparatus/check', 'Data/check', 'Transport/check', 'Timing/check', 'Timing/exact'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')
if opt.lean:
    for name in ('Rest/Rest', 'Shared/Shared', 'Packets/Packets', 'Timing/Timing'):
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


            for bt,v,ray in [('ellipse',3.2,'No'),('flat',4,'No'),('hyper',4.5,'Yes')]:
                page.click('#'+bt)
                assert float(value('ratio')[:-1])==v and value('beam')==ray
                ok()
            for bt,v in [('right',1),('under',.8),('over',1.2)]:
                page.click('#'+bt)
                forward=2*(1-v)*(2-v/2)
                assert abs(float(value('forward'))-forward)<1e-8
                assert abs(float(value('back'))+forward/v**2)<.005
                ok()
            for v in (4.5,5,5.95,6,6.5):
                page.locator('#last').fill(str(v))
                assert abs(float(value('det').split()[-1])-10*(6-v))<1e-8
                assert (v==6)==value('fit').startswith('All nine')
                ok()
            for bt,want in [('predict','6'),('reset','5')]:
                page.click('#'+bt)
                assert value('target')==want
            page.goto((root/'Timing/index.html').as_uri())
            links(root/'Timing')
            sys.path.insert(0,str(root/'Timing'))
            sys.dont_write_bytecode=True
            from exact import lower
            sys.path.pop(0)
            for i in range(21):
                page.locator('#signs').fill(str(i))
                assert value('match-points').split()[0]==f'{100*(2*i-20)/218:.2f}'
                lo,hi=lower(20,2*i-20),-lower(20,20-2*i)
                assert value('sign-range')==f'Exact 95% interval from {100*lo/218:.2f} to {100*hi/218:.2f} points'
                ok()
            page.close()
        browser.close()
        print('Four widths. Mechanics, geometry and all IDA timing scores passed.')
print('PASS')
