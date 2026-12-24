"""R104 offline replay. No access to earlier working directories is needed."""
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
src=read('Bridge.lean')
assert not re.search(r'\b(sorry|axiom|admit|native_decide)\b',src)
log=read('Bridge-log.txt').strip().splitlines()
names=re.findall('(?m)^#print axioms (.*)$',src)
assert len(log)==len(names)==18
for line,n in zip(log,names):
    assert line.startswith("'"+n+"' ")
    if line.endswith('does not depend on any axioms'):continue
    deps=line.split('depends on axioms: [')[1].rstrip(']').split(', ')
    assert set(deps)<={'propext','Classical.choice','Quot.sound'}
print(len(expected.splitlines()),'files matched. 18 saved dependency reports. Local Markdown links checked.',flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('Gravity','Turn','Volume','Waves','Closure','Ordering','Marker'):
        run([sys.executable,'-B',name+'/check.py'],name+'/results.txt')
if opt.lean:run(['lean','-j4','-DwarningAsError=true','Bridge.lean'],'Bridge-log.txt')
if opt.browser:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pl:
        b=pl.chromium.launch(executable_path=opt.browser,headless=True)
        for w in (320,390,768,1200):
            page=b.new_page(viewport={'width':w,'height':970},device_scale_factor=.75)
            errs=[]
            page.on('pageerror',lambda e:errs.append(str(e)))
            page.goto((root/'index.html').as_uri())
            def value(name):return page.locator('#'+name).inner_text()
            def ok():
                assert not errs,errs
                assert page.evaluate('document.documentElement.scrollWidth')<=w
            ok()
            for name,target in [('minus',.43892296),('zero',.79370053),('plus',.98245515)]:
                page.click('#'+name)
                for dr in [-50,0,50]:
                    page.locator('#drift').fill(str(dr))
                    for h in (1,10,20):
                        page.locator('#h').fill(str(h))
                        assert float(value('ein'))==1
                        result=float(value('bounce'))
                        if h==10:assert abs(result-target)<5.1e-6
                        if h==1:assert result>target
                        if h==20:assert result<target
                        ok()
            page.click('#reset')
            assert value('bounce')=='0.79370'
            assert page.locator('#drift').input_value()=='0'
            assert page.locator('#h').input_value()=='10'
            for f in page.locator('a').evaluate_all("links=>links.map(x=>x.getAttribute('href'))"):
                assert (root/f).is_file()
            page.close()
        b.close()
        print('4 widths, 108 settings, resets and local links passed.')
print('PASS')
