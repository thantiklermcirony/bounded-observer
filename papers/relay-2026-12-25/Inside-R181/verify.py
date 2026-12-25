"""R181 offline replay. Lean mode requires the pinned Mathlib environment."""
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
lean_report('ClockWeb','ClockWeb',15)
print(len(expected.splitlines()),"files matched. 15 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('records','network','paths','signs','echo'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled181-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in ('ClockWeb',):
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

            from math import exp,ceil
            assert value('active')=='1 · 2' and value('best')=='0'
            page.click('#flip0')
            assert 'Exact' in value('explanation')
            page.click('#connect')
            assert value('best')=='1'
            page.click('#fit')
            ok()
            cases=page.evaluate("""()=>{
              let out=[];
              for(let j=0;j<2;j++)for(let m=0;m<8;m++){
                full=!!j; mask=m;draw();
                out.push([j,m, [0,1,2].map(i=>sign(i,m)),diff(m),diff(fit())]);
              }
              return out;
            }""")
            assert len(cases)==16
            for j,m,signs,mis,best in cases:
                f=[1-2*(m>>i&1) for i in range(3)]
                assert signs==[f[0]*f[1],-f[1]*f[2],-f[2]*f[0]]
                assert mis==(signs if j else signs[:1]).count(1) and best==j
            page.click('#reset')
            vals=page.evaluate("""()=>Array.from({length:24},(_,i)=>{
              el('dimension').value=i+1;draw();return +el('needed').textContent})""")
            assert vals==[max(1,i//2) for i in range(1,25)]
            page.click('#second')
            page.press('#runs','ArrowRight')
            assert value('number')=='910'
            page.select_option('#noise','0.001')
            ok()
            rows=page.evaluate("""()=>{
              const vals=[];
              for(let e of [0,0.001])for(let n=100;n<=1800;n+=10){
                el('noise').value=e;el('runs').value=n;calc();
                vals.push([e,n,...['false','miss'].map(x=>parseFloat(el(x).textContent))]);
              }
              return vals;
            }""")
            assert len(rows)==342
            for e,n,fa,miss in rows:
                for bound,reading in [(n*(.00017+e)**2,fa),(exp(-n*(.08-e)**2),miss)]:
                    assert -1.e-9 <= reading-100*bound <= .000100001
            page.click('#baseline')
            assert value('number')=='900' and page.input_value('#noise')=='0'
            ok()
            page.click('#first')
            ok()
            page.close()
        browser.close()
        print('16 sign settings, 24 dimensions and 342 error comparisons at each of four widths. PASS.')
print('PASS')
