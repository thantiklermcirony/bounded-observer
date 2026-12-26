"""R220 offline replay. Lean mode requires the pinned Mathlib environment."""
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
reports={'Evidence':7,'Endpoint':8}
for name,count in reports.items():lean_report(name,name+'220',count)
assert sum(reports.values())==15
print(len(expected.splitlines()),"files matched. 15 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('shape','sectors','pulse','timing','control','springs'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled220-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in reports:
            run(['lean','-j4','-DwarningAsError=true','-o',str(Path(tmp)/(name+'.olean')),name+'.lean'],name+'-log.txt')


if opt.browser:
    from playwright.sync_api import sync_playwright
    from math import erf,sqrt,exp
    import json
    from sectors import curve
    def oracle(n,L):
        eta=(4*n+1)/(2*n+1)**2
        return [(1+v)/2 for v in (erf(sqrt(L*eta/2)),curve(n,L),
                       curve(n,L,[0,2],[.5,.5]),sqrt(1-exp(-L)))]
    density=json.loads(read('shape.json'))['density']
    with sync_playwright() as pl:
        browser=pl.chromium.launch(executable_path=str(Path(opt.browser).resolve()),headless=True)
        for width in (320,390,800,1280):
            page=browser.new_page(viewport={'width':width,'height':920})
            errors=[]
            page.on('pageerror',lambda e:errors.append(str(e)))
            page.goto((root/'index.html').as_uri())
            for link in page.locator('a').all():
                assert (root/link.get_attribute('href')).is_file()
            assert page.evaluate('weights')==density
            val=page.evaluate("Array.from({length:1001},(_,i)=>trial(i/250))")
            assert abs(sum(val)/250-1)<1e-8 and abs(sum(i*f for i,f in enumerate(val))/250**2-1)<1e-8
            for n,L in enumerate((.1,.7,1.,3.),1):
                page.evaluate("([n,L])=>{$('links').value=n;$('signal').value=L;update()}",[n,L])
                computed=page.evaluate("([n,L])=>stats(n,L)",[n,L])
                assert max(abs(v-w) for v,w in zip(computed,oracle(n,L)))<1e-6
                eta=(4*n+1)/(2*n+1)**2
                assert abs(float(page.locator('#ratio').inner_text())-(477.9*L*eta**2/(1-exp(-L)))**.2)<.00051
                for j in range(3):
                    page.locator('#pick button').nth(j).click()
                    assert page.locator('#cost').inner_text()==f'{2**(4*n+j+1):,}×'
                    assert page.evaluate("document.documentElement.scrollWidth<=window.innerWidth")
                    assert page.locator('#path path').count()>3
            page.locator('#reset').click()
            assert page.locator('#cost').inner_text()=='8,192×' and not errors
            page.close()
            print('Offline visual passed at width',width,flush=True)
        browser.close()
print('R220 replay complete.')
