"""R212 offline replay. Lean mode requires the pinned Mathlib environment."""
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
reports={'Kinetic':5,'Collision':9}
for name,count in reports.items():lean_report(name,name+'212',count)
assert sum(reports.values())==14
print(len(expected.splitlines()),"files matched. 14 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('action','collision','inverse'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled212-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in reports:
            run(['lean','-j4','-DwarningAsError=true','-o',str(Path(tmp)/(name+'.olean')),name+'.lean'],name+'-log.txt')


if opt.browser:
    from playwright.sync_api import sync_playwright
    import math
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
            assert page.locator('#estimate').inner_text()=='0.4422'
            page.locator('#flip').click()
            assert page.locator('#force').inner_text()=='-1.000'
            assert page.locator('#estimate').inner_text()=='0.4422'
            page.locator('#reset').click()
            grid=page.evaluate("""()=>{
              const res=[];
              for(const k of [1,-1]){
                if(k<0)el("flip").click();
                for(let j=0;j<=40;j++) for(let i=0;i<=20;i++){
                  el('t').value=j/8; el('l').value=i/10;
                  el('t').dispatchEvent(new Event('input'));
                  res.push([j/8,i/10,k,+el("marker").getAttribute("cx"),+el("marker").getAttribute("cy"),el("estimate").textContent]);
                }
              }
              return res;
            }""")
            assert len(grid)==1722
            for t,l,k,x,y,b in grid:
                w=k*l
                X=math.sin(t*w)/w if w else t
                Y=(1-math.cos(w*t))/w if w else 0.
                assert 7<x<413 and 7<y<403
                assert abs(105+50*X-x)<1e-9 and abs(205-50*Y-y)<1e-9
                if t:assert abs(2*Y/(k*t*t)-float(b))<.0000500001
                else:assert b=='Undefined'
                assert abs((math.cos(t*w)**2+math.sin(t*w)**2+3)/2-2.)<1e-14
            assert page.evaluate("document.documentElement.scrollWidth<=window.innerWidth")
            assert not errors,errors
            page.close()
            print(width,'px matched. Sign switch, reset and 1722 trajectories and estimates.',flush=True)
        browser.close()
print('R212 replay complete.')
