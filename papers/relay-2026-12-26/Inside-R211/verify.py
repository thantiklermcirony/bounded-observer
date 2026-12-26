"""R211 offline replay. Lean mode requires the pinned Mathlib environment."""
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
    lines=read(base+('-lean.txt' if base=='Lift' else '-log.txt')).strip().splitlines()
    names=[k if '.' in k else ns+'.'+k for k in re.findall('(?m)^#print axioms (.*)$',src)]
    assert len(lines)==len(names)==n
    assert [ns+'.'+k for k in re.findall(r'(?m)^theorem (\w+)',src)]==names
    for line,name in zip(lines,names):
        assert line.startswith("'"+name+"' ")
        if line.endswith('does not depend on any axioms'):continue
        deps=line.split('depends on axioms: [')[1].rstrip(']').split(', ')
        assert set(deps)<={'propext','Classical.choice','Quot.sound'}
reports={'Balance':11,'Lift':12,'Detector':9,'Growth':8}
for name,count in reports.items():lean_report(name,name+'211',count)
assert sum(reports.values())==40
print(len(expected.splitlines()),"files matched. 40 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('cycles','detectors','interaction','scaling','screen','skew'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled211-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in reports:
            run(['lean','-j4','-DwarningAsError=true','-o',str(Path(tmp)/(name+'.olean')),name+'.lean'],name+('-lean.txt' if name=='Lift' else '-log.txt'))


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
            assert '217' in page.locator('#band').inner_text()
            page.locator('#zero').click()
            assert page.locator('#ratio').inner_text()=='1.00×'
            page.locator('#turn').click()
            assert page.locator('#ratio').inner_text()=='256.00×'
            page.locator('#ordinary').click()
            assert page.locator('#ratio').inner_text()=='1.00×'
            grid,costs=page.evaluate("""()=>{
                const g=[],b=[];
                for(let a=0;a<=90;a+=3)for(let j=100;j<=200;j+=5){
                  el('angle').value=a;el('speed').value=j/100;
                  el('angle').dispatchEvent(new Event('input'));
                  g.push([a,j,parseFloat(el('ratio').textContent),+el('front').getAttribute('ry'),+el('right').getAttribute('x'),+el('right').getAttribute('y')]);
                }
                for(let i=1;i<=16;i++){
                  el('scale').value=i;el('scale').dispatchEvent(new Event('input'));
                  b.push([i,parseFloat(el('cost').textContent),parseFloat(el('b1').style.width)]);
                }
                return [g,b]
            }""")
            assert len(grid)==651 and len(costs)==16
            for a,j,r,b,x,y in grid:
                c=j/100
                d=math.radians(a)
                assert abs((1-(1-c**-2)*math.sin(d)**2)**-4-r)<.00500001
                assert abs(b-68*c)<1e-10 and abs(x-104*math.cos(d))<1e-10
                assert abs(y-6+104*math.sin(d))<1e-10
            for R,cost,w in costs:
                assert cost==R**2 and abs(w-100/R**2)<.0001
            assert page.evaluate("document.documentElement.scrollWidth<=window.innerWidth")
            assert not errors,errors
            page.close()
            print(width,'px matched. Controls, 651 rotations and speeds, 16 impulse costs.',flush=True)
        browser.close()
print('R211 replay complete.')
