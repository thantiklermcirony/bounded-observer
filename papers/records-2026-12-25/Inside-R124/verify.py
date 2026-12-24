"""R124 offline replay. No access to earlier working directories is needed."""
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
lean_report('Axis/Axis', 'Axis', 20)
lean_report('Cycle/Cycle', 'Cycle', 16)
lean_report('Move/Move', 'Move', 28)
lean_report('Reference/Reference', 'Reference', 17)
lean_report('Shape/Shape', 'Shape', 42)
lean_report('Shape/Merge', 'Merge', 31)
lean_report('Shape/Chords', 'Chords', 10)
lean_report('Shape/Split', 'Split', 31)
lean_report('Shape/Cap', 'Cap', 20)
print(len(expected.splitlines()),"files matched. 215 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('Axis/check', 'Cycle/check', 'Lab/check', 'Lines/check', 'Lines/window', 'Move/check', 'Reference/check', 'Shape/capacity', 'Shape/check', 'Shape/split', 'Shape/cap'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')
if opt.lean:
    for name in ('Axis/Axis', 'Cycle/Cycle', 'Move/Move', 'Reference/Reference', 'Shape/Shape', 'Shape/Merge', 'Shape/Chords', 'Shape/Split', 'Shape/Cap'):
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


            for key,goal in [('coin0','1'),('coin1','1/2'),('coin2','1/4'),('coin3','1/8')]:
                page.click('#'+key)
                assert value('outcome')==goal
                ok()
            for v,d in [('0','2'),('4','4'),('8','16'),('15','2')]:
                import math
                page.locator('#cap').fill(v)
                page.locator('#dim').select_option(d)
                assert value('bound')==f'{math.log2(1+(int(d)-1)*2**-int(v)):.6f}'
                ok()
            for key,goal in [('two','1'),('near','2.2781'),('perfect','2.6667')]:
                page.click('#'+key)
                assert value('ring')==goal
                ok()
            for key,goal in [('measure','0.3045'),('extend','0.3246')]:
                page.click('#'+key)
                assert value('lab')==goal
                ok()
            for key,goal in [('at4','50.0000%'),('return','99.99999%'),('at14','50.0000%'),('at25','50.0000%')]:
                page.click('#'+key)
                assert value('read')==goal
                ok()
            links(root)
            page.close()
        browser.close()
        print('Four widths, encodings, cost limits, path tests, mark times, both data curves and links passed.')
print('PASS')
