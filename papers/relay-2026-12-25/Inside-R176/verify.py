"""R176 offline replay. Lean mode requires the pinned Mathlib environment."""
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
lean_report('ClockSlice','ClockSlice',23)
print(len(expected.splitlines()),"files matched. 23 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('control','surface','expansion','matched','track'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled176-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in ('ClockSlice',):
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

            for f in page.locator('a').evaluate_all("links=>links.map(x=>x.getAttribute('href'))"):
                assert (root/f).is_file() and (root/f).resolve().is_relative_to(root)

            rows=page.evaluate('''() => {
              const result=[];
              for(let c=20;c<=80;c+=3)for(let m=120;m<=200;m+=4){
                el("curv").value=c;el("speed").value=m;el("wave").value=(c+5)/100;render();
                result.push([c,m,...["obs","pred","slope","cs"].map(k=>Number(el(k).textContent)),
                  ...["cx","cy"].map(k=>Number(el("third").getAttribute(k))),
                  el("result").textContent,el("waveTest").textContent]);
              }
              return result;
            }''')
            for c,m,obs,pred,slope,cs,x,z,report,wave in rows:
                e=(1+c/100)/(m/100)**2
                assert abs(obs-e)<=.000501 and abs(pred-(1+c/100)/4)<=.000501
                assert slope==.25 and abs(cs-(c+5)/100)<1e-9
                assert abs(x-64-331*(c/100+.5))<1e-8 and abs(z-259+163*e)<1e-8
                assert ('falls on' in report)==(m==200)
                assert ('agrees' in wave)==(c+5==50)
            page.click('#reset')
            assert value('obs')==value('pred')=='0.400'
            page.click('#wrong')
            assert value('obs')=='1.111' and 'above' in value('result')
            assert float(value('source'))>3
            page.click('#calibrate')
            assert value('cs')=='0.833' and value('source')=='3.000'
            page.click('#reset')
            page.click('#same')
            assert value('obs')=='0.400'
            page.press('#wave','ArrowRight')
            assert value('cs')=='0.510' and 'differs' in value('waveTest')
            page.press('#curv','ArrowRight')
            assert value('cy')=='0.610'
            ok()
            page.close()
        browser.close()
        print('441 combinations, plotted positions, clock controls and trial speeds at each of four widths. PASS.')
print('PASS')
