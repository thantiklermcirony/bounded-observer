"""R180 offline replay. Lean mode requires the pinned Mathlib environment."""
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
lean_report('LayerLaw','LayerLaw',23)
print(len(expected.splitlines()),"files matched. 23 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('limit','cost','shells','readout','trial','local','contact','series','length'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled180-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in ('LayerLaw',):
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

            from math import pi,log10,exp,sqrt
            assert value('delta')=='0' and value('order')=='0 – 9'
            for d,sig in enumerate([-.5,-1/(3*pi),-5/(96*pi),-4/(189*pi*pi),-11/(4608*pi*pi)]):
                page.select_option('#depth',str(d))
                assert value('delta')=='0'
                a,b=page.evaluate('d=>[responses(d,false),responses(d,true)]',d)
                assert len(a)==len(b)==3*d+2 and a[:-1]==b[:-1]
                assert abs(b[-1]-a[-1]-sig)<2e-11
                page.click('#reveal')
                assert abs(float(value('delta'))/sig-1)<6e-6
                assert page.locator('#row .diff').count()==1
                ok()
                page.click('#reset')
                page.press('#power','Home')
                assert value('term')=='constant'
            page.click('#second')
            page.press('#sample','ArrowRight')
            page.press('#travel','ArrowRight')
            assert value('sval')=='33' and value('tval')=='1.1'
            page.select_option('#layer','1')
            assert value('which')=='Wire'
            rows=page.evaluate("""()=>{
                let rows=[];
                for(let j of [1,2,3])for(let a=5;a<=30;a+=1)for(let x of [10,32,63,100]){
                  el('layer').value=j;el('travel').value=a;el('sample').value=x;plot();
                  rows.push([j,a,x,Number(el('scale').textContent),
                       Number(el('chart').querySelector('circle').getAttribute('cy'))]);
                }
                return rows;
            }""")
            assert len(rows)==312
            for j,a,s,v,y in rows:
                t=a/10
                f=exp(-s*t)/s*(s**(-3.5)/sqrt(2*pi*t))**(j-1)
                assert abs(log10(f)-v)<.000501 and 31<=y<=215
            ok()
            page.click('#first')
            ok()
            page.close()
        browser.close()
        print('Five matched depths, 312 length cases and controls at each of four widths. PASS.')
print('PASS')
