"""R208 offline replay. Lean mode requires the pinned Mathlib environment."""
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
reports={'Determination':17,'Span':11,'Gate':19,'Rail':29,'Cycle':23,'Threshold':7}
for name,count in reports.items():lean_report(name,name,count)
assert sum(reports.values())==106
print(len(expected.splitlines()),"files matched. 106 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('static','triangle','plate','clock','exchange','example','calibrate','threshold'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled208-') as tmp:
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
            import math
            import numpy as np
            from scipy.special import jv
            assert page.evaluate("document.documentElement.scrollWidth<=window.innerWidth")
            for dev,button in enumerate(['#zero','#neg']):
                page.locator(button).click()
                assert page.locator(button).get_attribute("aria-pressed")=="true"
                for sel,degrees in [('flip',180*(1-dev)),('half',90),('same',180*dev)]:
                    page.locator('[data-val="'+sel+'"]').click()
                    assert int(page.locator("#phase").input_value())==degrees
                assert float(page.locator("#rmse").inner_text())<float(page.locator("#reverse").inner_text())
            for button in page.locator('[data-time]').all():
                button.click()
                assert float(page.locator("#time").input_value())==float(button.get_attribute("data-time"))
            records,tests,waits=page.evaluate("""()=>{
              const checks=[];
              for(const d of [0,1]){
                select(d);
                for(let i=0;i<142;i++){
                  el('phase').value=(i*13)%181;el('point').value=i;
                  el('phase').dispatchEvent(new Event('input'));
                  checks.push([d,i,+el('phase').value,...['obs','pred','diff','rmse','reverse'].map(k=>+el(k).dataset.value)]);
                }
              }
              const delays=[];
              for (let k=0;k<=320;k++){
                el('time').value=k/4;el('time').dispatchEvent(new Event('input'));
                delays.push([k/4,+el('timed').dataset.value,+el('passive').dataset.value])
              }
              return [data,checks,delays]
            }""")
            rows=np.loadtxt(root/'Fig2.csv',delimiter=',',skiprows=1)
            assert np.array_equal(rows,records) and rows.shape==(142,3)
            def prediction(dev,angle):
                a,b,c,d=((11.879,11.792,11.587,11.734),(11.781,11.884,11.736,11.238))[dev]
                M=np.array([[a,b],[c,d*np.exp(1j*np.deg2rad(angle))]])*(2*np.pi)
                l,V=np.linalg.eigh(M@M.T.conj())
                return abs((V[1]*V[0].conj())@np.cos(np.outer(np.sqrt(np.maximum(0,l)),rows[:,0])))**2
            assert len(tests)==284 and len(waits)==321
            for dev,i,angle,*shown in tests:
                assert angle==(i*13)%181
                y=rows[:,dev+1]
                p=prediction(dev,angle)
                def rms(q):return np.sqrt(np.mean((q-y)**2))
                check=[y[i],p[i],abs(y[i]-p[i]),rms(p),rms(prediction(dev,180*(1-dev)))]
                assert np.allclose(shown,check,atol=1e-9,rtol=0)
            for t,early,late in waits:
                assert abs(early-.5-.5*math.sin(t/math.sqrt(6))**4)<1e-10
                q=.5 if not t else 1-.5*sum((j*jv(j,2*t)/t)**2 for j in [1,2,3,4])
                assert abs(q-late)<1e-10
            assert not errors,errors
            page.close()
            print(width,'px matched. Buttons, 284 trace readings and 321 delays checked.',flush=True)
        browser.close()
print('R208 replay complete.')
