"""R215 offline replay. Lean mode requires the pinned Mathlib environment."""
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
reports={'Current':11,'Escape':6,'Bind':15,'Forecast':5}
for name,count in reports.items():lean_report(name,name+'215',count)
assert sum(reports.values())==37
print(len(expected.splitlines()),"files matched. 37 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('bound','predict','run'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled215-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in reports:
            run(['lean','-j4','-DwarningAsError=true','-o',str(Path(tmp)/(name+'.olean')),name+'.lean'],name+'-log.txt')


if opt.browser:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pl:
        browser=pl.chromium.launch(executable_path=str(Path(opt.browser).resolve()),headless=True)
        for width in (320,390,800,1280):
            page=browser.new_page(viewport={'width':width,'height':920})
            errors=[]
            page.on('pageerror',lambda e:errors.append(str(e)))
            page.goto((root/'index.html').as_uri())
            for link in page.locator('a').all():
                assert (root/link.get_attribute('href')).is_file()
            assert page.evaluate("document.documentElement.scrollWidth<=window.innerWidth")
            samples=[[list(map(float,l.split()))[-2:] for l in part.splitlines()
                      if re.match('^ *[0-9]+ ',l) and len(l.split())==5] for part in read('run.txt').split('\ngamma=')[1:]]
            assert [len(r) for r in samples]==[11]*3
            assert page.evaluate('rows')==samples
            assert page.evaluate('mode')==2
            for j in range(3):
                page.locator('#modes button').nth(j).click()
                assert page.evaluate('mode')==j
                series=page.evaluate("""()=>{
                   const log=[];
                   for(let i=0;i<=10;i++){
                       el('time').value=i;el('time').dispatchEvent(new Event('input'));
                       log.push([+el('clock').textContent,...['a','b'].map(id=>Number(el(id).textContent.replace('−','-'))),
                                 el('plot').querySelectorAll('polyline').length]);
                   }return log;
                }""")
                for i,(t,a,b,n) in enumerate(series):
                    assert t==40*i and n==2
                    assert max(abs(x-y) for x,y in zip((a,b),samples[j][i]))<5.01e-6
                assert page.evaluate("document.documentElement.scrollWidth<=window.innerWidth")
            readings=page.evaluate("""()=>{
               const log=[];
               for(let i=-6;i<=6;i++){
                  el('offset').value=i;el('offset').dispatchEvent(new Event('input'));
                  log.push([+el('amplitude').textContent,el('verdict').textContent]);
               }return log;
            }""")
            for d,(a,v) in enumerate(readings,-6):
                assert abs(a-0.762742558414-d*1e-6)<1e-14
                assert v.startswith('Within' if abs(d)<=2 else 'Inconclusive')
            assert not errors,errors
            assert page.evaluate("document.documentElement.scrollWidth<=window.innerWidth")
            page.close()
        browser.close()
    print('Browser at 4 widths. Each checked 33 times across three trials and 13 synthetic calibration readings.')
print('R215 replay complete.')
