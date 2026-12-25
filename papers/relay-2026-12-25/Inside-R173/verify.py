"""R173 offline replay. Lean mode requires the pinned Mathlib environment."""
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
lean_report('Routes', 'Routes', 6)
lean_report('Phase', 'Phase', 7)
lean_report('Shell', 'Shell', 5)
lean_report('Motion', 'Motion', 7)
lean_report('Relay', 'Relay', 4)
lean_report('Beats', 'Beats', 5)
lean_report('Interval', 'Interval', 6)
print(len(expected.splitlines()),"files matched. 40 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('carriage', 'rays', 'rotation', 'beats', 'bulk', 'smooth', 'quantum'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled173-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in ('Routes','Phase','Shell','Motion','Relay','Beats','Interval'):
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
              const rows=[], el=k=>document.getElementById(k);
              const vals=[...Array.from({length:91},(_,i)=>[i,63,54]),
                          ...Array.from({length:101},(_,i)=>[65,i,78]),
                          ...Array.from({length:91},(_,i)=>[42,87,i])];
              for(const i of [0,17,52,90])for(const j of [0,49,100])for(const k of [0,3,90]) vals.push([i,j,k]);
              for(let [i,j,k] of vals){
                el('speed').value=i;el('clock').value=j;el('ratio').value=k;
                el('ratio').dispatchEvent(new Event('input'));
                rows.push([i,j,k,...JSON.parse(el('graph').dataset.values),
                   el('gap').textContent,document.documentElement.scrollWidth]);
              }
              return rows;
            }''')
            assert len(rows)==319
            import math
            for i,j,k,rate,H,diff,a,b,visible,width in rows:
                assert width<=w
                v=i/100
                d=1-v**2
                t=1-v**2*(1-j/100)
                assert abs(rate-math.sqrt(t))<1e-13 and abs(H-d/t)<1e-13
                assert abs(a-1+k/100)<1e-13 and abs(b-1+k/100*H)<1e-13
                assert abs(b-a-diff)<1e-13 and abs(float(visible)-diff)<.00005001
                if k and d>0: assert abs((1-b)/(k/100)-H)<1e-12
            for button,reading in [('cover','+0.2304'),('rel','0.0000'),('same','0.0000')]:
                page.click('#'+button)
                assert value('gap')==reading
            page.press('#ratio','ArrowRight')
            assert value('nu')=='0.01' and value('gap')=='+0.0036'
            page.press('#speed','ArrowLeft')
            assert value('beta')=='0.59'
            page.press('#clock','ArrowLeft')
            assert value('mix')=='99%'
            ok()
            page.close()
        browser.close()
        print('319 settings, inversion, presets and keyboard at each of four widths. PASS.')
print('PASS')
