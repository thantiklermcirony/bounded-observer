"""R226 offline replay. Lean mode requires the pinned Mathlib environment."""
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
reports={'Rulers':27}
for name,count in reports.items():lean_report(name,name+'226',count)
assert sum(reports.values())==27
print(len(expected.splitlines()),"files matched. 27 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('carrier','dimension','joint','scale','amplitude','gravity','paths','tides'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled226-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in reports:
            run(['lean','-j4','-DwarningAsError=true','-o',str(Path(tmp)/(name+'.olean')),name+'.lean'],name+'-log.txt')

if opt.browser:
    from playwright.sync_api import sync_playwright
    from math import sqrt
    with sync_playwright() as pl:
        browser=pl.chromium.launch(executable_path=opt.browser,headless=True)
        for width in (320,390,800,1280):
            page=browser.new_page(viewport={'width':width,'height':820})
            errors=[]
            page.on('pageerror',lambda exc:errors.append(str(exc)))
            page.goto((root/'index.html').as_uri())
            def check(v,c):
                values=page.locator('#rows tr').evaluate_all(
                  '(rs)=>rs.map(r=>[...r.cells].slice(1).map(x=>+x.textContent))')
                assert len(values)==3
                for s,row in zip([.25,1.,4.],values):
                    w=3-s
                    fit=w if v is None else 4*v*s-c*(1+s)/sqrt(s)
                    assert max(abs(a-b) for a,b in zip(row,[s,sqrt(s),w,fit,abs(w-fit)],strict=True))<.00051
                assert page.evaluate('document.documentElement.scrollWidth')<=width
            check(-.25,-1.2)
            page.locator('#only').click()
            assert page.locator('#gravity').is_disabled()
            check(None,None)
            page.locator('#both').click()
            page.locator('#best').click()
            check(-.25,-4/3)
            assert page.locator('#miss').inner_text()=='0.333'
            for v,c in ((-60,-120),(60,120),(42,-33),(0,0),(-22,51)):
                page.evaluate("""([v,c])=>{for(const [id,x] of [['vacuum',v],['gravity',c]]){
                    let e=document.getElementById(id);e.value=x;e.dispatchEvent(new Event('input'))}}""",[v,c])
                check(v/100,c/60)
            page.locator('#edges').click()
            check(-.25,-1.2)
            data=page.evaluate("""()=>{let all=[],e=document.getElementById('curvature');
              for(let i=-299;i<=-101;i++){
                e.value=i;e.dispatchEvent(new Event('input'));
                all.push([...document.querySelectorAll('#powers tr')].map(
                  tr=>[...tr.cells].slice(1).map(c=>Number(c.textContent))));
              }return all}""")
            assert len(data)==199
            for j,rows in enumerate(data):
                r=(j-299)/100
                for k,row in zip((0,4,5,6),rows,strict=True):
                    s=1 if not k else (r+k)/(k-2)
                    assert max(abs(a-b) for a,b in zip(row,[sqrt(s),2+r,1,1/s],strict=True))<.00051
            assert not errors,errors
            page.close()
            print('Browser passed',width,'px, count fits and 199 curvature values.')
        browser.close()
print('R226 replay complete.')
