"""R168 offline replay. Lean mode requires the pinned Mathlib environment."""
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
lean_report('Tilt', 'Tilt', 9)
lean_report('Echo', 'Echo', 5)
lean_report('Front', 'Front', 6)
lean_report('Memory', 'Memory', 4)
lean_report('Future', 'Future', 5)
print(len(expected.splitlines()),"files matched. 29 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('propagate', 'reader', 'wire', 'noise', 'five', 'forecast', 'bath', 'carrier', 'wavecheck'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled168-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in ('Tilt','Echo','Front','Memory','Future'):
            run(['lean','-j4','-DwarningAsError=true','-o',str(Path(tmp)/(name+'.olean')),name+'.lean'],name+'-log.txt')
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

            if w==320:
                import forecast
                U=forecast.tick()
                law=[forecast.readout(a,15) for a in (U,[r[::6] for r in U[::6]])]
                data=[[forecast.bounds(pair,n,[1024])[1024] for pair in law] for n in range(1,16)]
                expect=[[0]+forecast.exact(a,[1400],stream=True) for a in (U,[r[::6] for r in U[::6]])]
            assert page.locator('#experiment[data-verified=true][data-crossover="438"]').count()==1
            for f in page.locator('a').evaluate_all("links=>links.map(x=>x.getAttribute('href'))"):
                assert (root/f).is_file() and (root/f).resolve().is_relative_to(root)
            rows=page.evaluate('''() => {
              const result=[], el=k=>document.getElementById(k)
              for(let j=0;j<=1400;j++){
                el("ticks").value=j;
                el("ticks").dispatchEvent(new Event("input"));
                result.push([+el("current").dataset.value,+el("gap").dataset.points,
                    ...["kept","erased"].flatMap(id=>[+el(id).dataset.value,+el(id).dataset.contrast])]);
              }
              return result;
            }''')
            assert len(rows)==1401
            for t,(j,gap,a,b,c,d) in enumerate(rows):
                p,q=[arr[t]*1e-15 for arr in expect]
                assert j==t and abs(gap-50*abs(p-q))<1e-8
                assert max(abs(b-p),abs(d-q),abs(a-(1+p)/2),abs(c-(1+q)/2))<2e-10
            page.click('[data-tick="1024"]')
            page.press('#ticks','ArrowRight')
            assert int(page.input_value('#ticks'))==1025
            page.click('#minus')
            assert int(page.input_value('#ticks'))==1024
            page.click('[data-tick="4"]')
            ok()
            for n,bounds in enumerate(data,1):
                page.eval_on_selector('#cut',"(el,n)=>{el.value=n;el.dispatchEvent(new Event('input'))}",n)
                for tag,(a,b) in zip('AB',bounds):
                    loc=page.locator('#interval'+tag)
                    assert a==int(loc.get_attribute('data-lo')) and b==int(loc.get_attribute('data-hi'))
                assert page.locator('#call').get_attribute('data-winner')==('A' if n>=13 else 'unknown')
                ok()
            page.click('summary')
            ok()
            page.close()
        browser.close()
        print('1401 ticks, 15 forecast horizons, keyboard, presets and expansion at each of four widths. PASS.')
print('PASS')
