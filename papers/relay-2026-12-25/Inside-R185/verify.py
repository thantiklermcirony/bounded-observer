"""R185 offline replay. Lean mode requires the pinned Mathlib environment."""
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
lean_report('ScaleClock','ScaleClock',18)
print(len(expected.splitlines()),"files matched. 18 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('certificate','readout','ports','order','clock','tail','plateau'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled185-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in ('ScaleClock',):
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
            assert value('arrival')=='98.03%' and value('phase')=='3.1416 rad'
            page.click('#reset')
            assert value('gap')=='0.00000' and value('phase')=='0.0000 rad'
            page.click('#middle')
            assert value('gap')=='-0.07407'
            ok()
            page.click('#mean')
            page.click('#finish')
            assert value('arrival')=='50.00%' and value('ent')=='0.0000'
            ok()
            page.click('#reduced')
            assert value('ent')=='1.0000'
            rows=page.evaluate("""()=>{
              const rows=[];
              for(let i=0;i<=1000;i+=5){
                el('scale').value=i; draw();
                rows.push([i,parseFloat(el('phase').textContent),+el('gap').textContent,+el('ent').textContent])
              }
              return rows
            }""")
            assert len(rows)==201
            def field(a):
                q=2*(16561/4176+248833/(29928*a)+1531441/(727272*a*a))
                return q,1-3/a+2/(a*a)
            h=1/8000
            points=[field(1+(i+.5)*h) for i in range(8000)]
            def mix(x):
                q,d=x
                return 2*math.sqrt(q+d)-math.sqrt(q)-math.sqrt(q+2*d)
            phases=[0.]
            for x in points:
                phases.append(phases[-1]+h*165325*mix(x))
            for i,D,g,c in rows:
                a=1+i/1000
                target=phases[8*i]
                assert abs(target-D)<.000051 and abs(c-abs(math.sin(target/2)))<.000051
                assert abs(field(a)[1]/a-g)<.00000501
            page.click('#second')
            assert value('distance')=='0.3053'
            page.click('#basis')
            assert value('distance')=='0.0000'
            ok()
            page.click('#equal')
            assert value('distance')=='0.0000'
            page.click('#quarter')
            rows=page.evaluate("""()=>{
              const rows=[];
              for(let i=0;i<=500;i+=10){
                el('pop').value=i; mixture();
                rows.push([i/1000,+el('distance').textContent])
              }
              return rows
            }""")
            assert len(rows)==51
            def mean(p):
                return h*165325*math.fsum(d/(2*math.sqrt(q+p*d)) for q,d in points)
            for p,D in rows:
                t=math.sqrt(p*(1-p))*abs(math.sin((mean(p)-mean(1-p))/2))
                assert abs(t-D)<.000051
            ok()
            page.click('#first')
            ok()
            page.close()
        browser.close()
        print('201 scales and 51 label mixtures at each of four widths. PASS.')
print('PASS')
