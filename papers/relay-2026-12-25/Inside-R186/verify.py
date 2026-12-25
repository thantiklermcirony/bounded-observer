"""R186 offline replay. Lean mode requires the pinned Mathlib environment."""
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
lean_report('DensityClock','DensityClock',15)
print(len(expected.splitlines()),"files matched. 15 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('finite','counts','sample','cells','paths','echo'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled186-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in ('DensityClock',):
            run(['lean','-j4','-DwarningAsError=true','-o',str(Path(tmp)/(name+'.olean')),name+'.lean'],name+'-log.txt')
if opt.browser:
    from playwright.sync_api import sync_playwright
    from math import comb
    sys.dont_write_bytecode=True
    sys.path.insert(0,str(root))
    import counts
    base=counts.model(64)[1]
    def check_model(large,m):
        f=m/64
        if large:
            r=[counts.limiting(i) for i in range(481)]
            p=[sum(r[j]*comb(j,k)*f**k*(1-f)**(j-k) for j in range(k,len(r))) for k in range(11)]
            odd=sum(r[j]*(1-(1-2*f)**j)/2 for j in range(len(r)))
            score=1-2*odd-p[0]
        else:
            p=[sum(t*comb(j,k)*comb(64-j,m-k)/comb(64,m) for j,t in enumerate(base)) for k in range(m+1)]
            odd=sum(p[1::2])
            score=sum(p[2:-1:2])-odd
            p.extend([0.]*11)
        return [100*p[0],100*odd,100*(1-p[0]),score]+[100*x for x in p[:10]]+[100*(1-sum(p[:10]))]
    cases=[check_model(big,m) for big in [False,True] for m in range(0,65,2)]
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

            page.click('#none')
            assert value('score')=='0.0000' and value('empty')=='100.00%'
            page.click('#half')
            assert '0.00559' in value('compare')
            ok()
            page.click('#second')
            page.click('#edge')
            assert float(value('score'))<0
            page.press('#sample','ArrowRight')
            assert float(value('score'))>0
            page.click('#all')
            assert value('score')=='+0.5528'
            ok()
            page.click('#first')
            assert value('score')=='+0.5545'
            results=page.evaluate("""()=>{
              const out=[];
              for (const big of [false,true]){
                large=big;
                for(let i=0;i<=32;i++){
                  el('sample').value=i;render()
                  out.push(['empty','odd','any','score'].map(x=>parseFloat(el(x).textContent))
                  .concat(Array.from(document.querySelectorAll('.bar output'),x=>parseFloat(x.textContent))))
                }
              }
              return out;
            }""")
            assert len(results)==len(cases)==66
            for row,target in zip(results,cases):
                assert len(row)==len(target)==15
                for i,(r,t) in enumerate(zip(row,target)):
                    assert abs(r-t)<(.00005001 if i==3 else .005001),(width,i,r,t)
            ok()
            page.close()
        browser.close()
        print('66 retention settings with complete displayed distributions at each of four widths. PASS.')
print('PASS')
