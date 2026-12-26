"""R198 offline replay. Lean mode requires the pinned Mathlib environment."""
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
lean_report('Continuation','Continuation',3)
lean_report('Profiles','Profiles',5)
lean_report('Common','Common',6)
lean_report('Recover','Recover',7)
lean_report('Four','Four',5)
lean_report('Edge','Edge',4)
print(len(expected.splitlines()),"files matched. 30 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('edge', 'recover', 'calibrate', 'detector', 'evidence'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled198-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in ('Continuation', 'Profiles', 'Common', 'Recover', 'Four', 'Edge'):
            run(['lean','-j4','-DwarningAsError=true','-o',str(Path(tmp)/(name+'.olean')),name+'.lean'],name+'-log.txt')


if opt.browser:
    from playwright.sync_api import sync_playwright
    import numpy as np
    with sync_playwright() as pl:
        browser=pl.chromium.launch(executable_path=str(Path(opt.browser).resolve()),headless=True)
        for width in (320,390,800,1280):
            page=browser.new_page(viewport={'width':width,'height':920})
            errors=[]
            page.on('pageerror',lambda e:errors.append(str(e)))
            page.goto((root/'index.html').as_uri())
            for link in page.locator('a').all():
                assert (root/link.get_attribute('href')).is_file()
            for mode in ('0.1','1','10'):
                page.locator('[data-mode="'+mode+'"]').click()
                assert page.locator('[data-mode][aria-pressed=true]').count()==1
                for pos in ['0','45','90']:
                    button=page.locator('[data-p="'+pos+'"]')
                    button.click()
                    assert button.get_attribute('aria-pressed')=='true'
                    assert int(page.locator('#angle').input_value())==int(pos)
                prev=float(page.locator('#P').input_value())
                page.locator('#flip').click()
                assert abs(prev+float(page.locator('#P').input_value()))<1e-8
                rows=page.evaluate("""() => {
                  let out=[];
                  for(const speed of [-.95,-.5,0,.25,.95]){
                    el('P').value=speed
                    for(let ang=0;ang<=180;ang+=5){
                      el('angle').value=ang;el('angle').dispatchEvent(new Event('input'));
                      if(document.documentElement.scrollWidth>innerWidth)throw Error('overflow');
                      if(document.querySelectorAll('polygon').length!==1)throw Error('plot');
                      const val=id=>Number(el(id).textContent)
                      out.push([speed,ang,val('score'),val('equal'),el('velocity').textContent]);
                    }
                  }return out;
                }""")
                assert not errors and len(rows)==185,errors
                for v,a,F,B,value in rows:
                    x=v*np.cos(np.deg2rad(a))
                    S=float(mode)*(v*v-x*x)
                    assert abs(F-S/(1-x)**2)<5.1e-10
                    assert abs(B-S/(1+x)**2)<5.1e-10
                    if a in (0,180) or v==0:assert value=='Unavailable'
                    else:assert abs(float(value)-x)<5.1e-7
            page.close()
        browser.close()
        print("555 paired detector cases and direction controls verified at each of four widths.")
print("PASS")
