"""R126 offline replay. No access to earlier working directories is needed."""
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
lean_report('Device/Rank', 'Rank', 31)
lean_report('Finite/Window', 'Window', 43)
lean_report('Packet/Travel', 'Travel', 34)
lean_report('Scattering/Scatter', 'Scatter', 32)
print(len(expected.splitlines()),"files matched. 140 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('Device/check', 'Device/switches', 'Finite/check', 'Packet/bounds', 'Scattering/test', 'Time/check', 'rivals'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')
if opt.lean:
    for name in ('Device/Rank', 'Finite/Window', 'Packet/Travel', 'Scattering/Scatter'):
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


            def checks(id,values):
                for key,goal in values:
                    page.click('#'+key)
                    assert value(id)==goal,(id,value(id),goal)
                    ok()
            checks('outcome',[('same','5'),('reverse','-5'),('apart','0')])
            for n in range(17):
                page.locator('#zeros').fill(str(n))
                assert value('outcome')=='0'
                ok()
            checks('outcome',[('reverse','-8'),('same','8')])
            checks('stage',[('begin','Launch and preparation'),('middle','Energy pulse slots'),('before','Before readout'),('end','Beyond the mark')])
            page.locator('#clock').fill('70')
            assert value('stage')=='Crossing the mark'
            ok()
            for n,expected in [(0,'0.00 – 2.00'),(27,'74.00 – 76.00')]:
                page.locator('#window').fill(str(n))
                assert value('span')==expected
                assert page.locator('#strips .on').count()==1
                ok()
            for i,n in enumerate([17,17,16,14,11,9]):
                page.click('#d'+str(i))
                assert value('rank')==str(n)+' of 17'
                assert page.locator('#grid .on').count()==n
                ok()
            links(root)
            page.close()
        browser.close()
        print('Four widths, three schedules, 17 counts, timing, spectral window, 6 calibration settings and links passed.')
print('PASS')
