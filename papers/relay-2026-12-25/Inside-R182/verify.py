"""R182 offline replay. Lean mode requires the pinned Mathlib environment."""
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
lean_report('InnerTick','InnerTick',10)
print(len(expected.splitlines()),"files matched. 10 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('one','gap','late','sharp','energy'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled182-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in ('InnerTick',):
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

            from math import pi
            assert value('prob')=='0%' and value('tick')=='7'
            page.click('#next')
            assert value('prob')=='100%' and value('sign')=='−1'
            page.click('#next')
            assert value('prob')=='0%' and value('tick')=='9'
            page.click('#reset')
            page.press('#d','ArrowRight')
            assert value('late')=='9' and value('tick')=='8'
            ok()
            states=page.evaluate("""()=>{
              let answers=[];
              for(let d=2;d<=16;d++){
                el('d').value=d;reset();
                for(let j=0;j<=d+1;j++){
                  el('step').value=j;dial();
                  answers.push([d,j,el('prob').textContent,+el('energy').textContent]);
                }
              }
              return answers;
            }""")
            assert len(states)==165
            for d,j,p,b in states:
                assert (p=='100%')==(j==d)
                assert abs(b-pi*d/(d+1))<=.00005001
            page.click('#second')
            page.click('#pin')
            assert value('low')==value('high')
            page.click('#peak')
            assert value('low')!=value('high')
            ok()
            triples=page.evaluate("""()=>{
              const rows=[];
              for(const a of [1,8,16,25,42,50,72,95,99]){
                for(let c=0;c<=100;c+=5){
                  el('a').value=a;el('c').value=c;plot();
                  rows.push([a,c,...['low','high'].map(x=>parseFloat(el(x).textContent))]);
                }
              }
              return rows;
            }""")
            assert len(triples)==189
            for a,c,lo,hi in triples:
                a=a/100
                c=c*4*a*(1-a)/100
                assert abs(lo-100*(c-a)**2/a)<.00501
                assert abs(hi-100*(1-(c+a-1)**2/(1-a)))<.00501
            page.click('#first')
            ok()
            page.close()
        browser.close()
        print('165 clock stages and 189 stationary envelopes at each of four widths. PASS.')
print('PASS')
