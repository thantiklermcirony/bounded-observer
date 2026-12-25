"""R184 offline replay. Lean mode requires the pinned Mathlib environment."""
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
lean_report('InsideClock','InsideClock',18)
print(len(expected.splitlines()),"files matched. 18 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('seven','price','spread','band','rigidity','challenge','scale'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled184-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in ('InsideClock',):
            run(['lean','-j4','-DwarningAsError=true','-o',str(Path(tmp)/(name+'.olean')),name+'.lean'],name+'-log.txt')
if opt.browser:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pl:
        browser=pl.chromium.launch(executable_path=opt.browser,headless=True)
        for width in (320,390,768,1200):
            page=browser.new_page(viewport={'width':width,'height':970},device_scale_factor=.75)
            errs=[]
            page.on('pageerror',lambda e:errs.append(str(e)))
            page.goto((root/'index.html').as_uri())
            def value(name):return page.locator('#'+name).text_content()
            def ok():
                assert not errs,errs
                assert page.evaluate('document.documentElement.scrollWidth')<=width
            ok()

            for f in page.locator('a').evaluate_all("links=>links.map(x=>x.getAttribute('href'))"):
                assert (root/f).is_file() and (root/f).resolve().is_relative_to(root)

            import math
            page.click('#finish')
            assert value('arrival')=='100.00%' and value('answer')=='Minus'
            page.click('#plus')
            assert value('arrival')=='100.00%' and value('answer')=='Plus'
            page.press('#moment','End')
            assert float(value('showMoment'))==385371/64
            page.click('#minus')
            assert float(value('showMoment'))==12033/2
            page.click('#reset')
            assert value('answer')=='—'
            ok()
            records=page.evaluate("""()=>{
              const rows=[];
              for(const s of [-1,1]){
                sign=s;
                for(let i=0;i<=200;i++){
                  el('time').value=i;el('moment').value=i%5+1;render();
                  rows.push([s,i,+el('showMoment').textContent,parseFloat(el('arrival').textContent),
                  Array.from(el('stops').querySelectorAll('b'),x=>parseFloat(x.style.height))])
                }
              }
              return rows;
            }""")
            assert len(records)==402
            for s,i,m,p,row in records:
                assert m==[21/4,231/8,1323/8,3927/4,385371/64 if s>0 else 12033/2][i%5]
                y=math.cos(math.pi*i/200)**2
                target=100*(1-y)**6*(1+3*y/4+21*y*y/16)
                assert abs(p-target)<.00501 and abs(row[-1]-target)<.001
                assert abs(sum(row)-100)<.001
            page.click('#second')
            ok()
            for d in [12,8,6]:
                page.select_option('#example',str(d))
                for j,a in enumerate([85/42,17/4,85/8],1):
                    page.click('#pilot'+str(j))
                    p=100*math.sin(j*math.pi/d)**4
                    m=100*math.sin(math.pi/d*(255/32)*(1-1/a)/math.log(2))**4
                    assert abs(float(value('ratio')[:-1])-a)<.000501
                    assert abs(float(value('pfull')[:-1])-p)<.00501
                    assert abs(float(value('pmiss')[:-1])-m)<.00501
                    ok()
            page.press('#size','Home')
            assert value('pfull')==value('pmiss')=='0.00%'
            page.click('#first')
            ok()
            page.close()
        browser.close()
        print('402 clock settings and nine expansion pairs at each of four widths. PASS.')
print('PASS')
