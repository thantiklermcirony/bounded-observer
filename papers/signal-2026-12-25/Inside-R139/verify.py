"""R139 offline replay. No access to earlier working directories is needed."""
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
lean_report('Rule/Rule', 'Rule', 6)
lean_report('Gain/Gain', 'Gain', 11)
lean_report('Readout/Cost', 'Cost', 9)
print(len(expected.splitlines()),"files matched. 26 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('Gain/check', 'Packets/check', 'Rule/check', 'Readout/check', 'Reference/check', 'Clock/check', 'Evidence/check', 'Floquet/check', 'Floquet/curve'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')
if opt.lean:
    for name in ('Rule/Rule', 'Gain/Gain', 'Readout/Cost'):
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


            series=[float(row.split()[1]) for row in read('Floquet/curve.txt').splitlines()]
            assert len(series)==180
            for mode,nmax in [('even',90),('all',180),('even',90)]:
                page.click('#'+mode)
                assert page.locator('#late polyline').get_attribute('points').count(',')==nmax
                for t in ((1,25,35,77,180) if mode=='all' else (2,24,34,36,120,180)):
                    page.locator('#cycle').fill(str(t))
                    assert int(value('n'))==t and float(value('value'))==series[t-1]
                    ok()
            for i,line in enumerate(read('Rule/check.txt').splitlines()[2:][::-1]):
                page.click('#s'+str(i))
                row=line.split()
                assert float(value('s'+str(i)))==float(row[1])
                assert value('calc')==row[5] and value('limit')==row[6]
                assert value('status').startswith('At' if i==2 else 'Below' if i<2 else 'Above')
                ok()
            for prob in (50,63,75,84,95,100):
                page.locator('#pc').fill(str(prob))
                for k in (1,2,3,10):
                    page.locator('#count').fill(str(k))
                    cap=(1-(prob/50-1)**2)**(k/2)
                    assert abs(float(value('retained')[:-1])-100*cap)<.0051
                    assert abs(float(value('spent')[:-1])-100*(1-cap))<.0051
                    ok()
            page.close()
        browser.close()
        print('Four widths. Both sampling choices, all five models and 24 recording settings passed.')
print('PASS')
