"""R204 offline replay. Lean mode requires the pinned Mathlib environment."""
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
lean_report('Scores','Scores',6)
lean_report('Order','OrderCheck',5)
lean_report('Triple','Triple',4)
lean_report('Gap','Gap',5)
lean_report('Mass','Mass',4)
lean_report('Probe','Probe',3)
print(len(expected.splitlines()),"files matched. 27 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('data','runs','three','precision','axes','lift','gap','mass','spectrum'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled204-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in ('Scores','Order','Triple','Gap','Mass','Probe'):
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
            import math,csv,itertools
            records=[list(map(int,row[1:-1])) for row in list(csv.reader(read("runs.csv").splitlines()))[1:]]
            assert page.evaluate('raw')==records
            def vals(row,t):
                g=row[0]
                freq=[row[k:k+3] for k in range(1,13,3)]
                if t==6:
                    return [(a+b-c-d)/(4*g) for a,b,c,d in zip(*freq)]
                a,b=list(itertools.combinations(freq,2))[t]
                return [(u-v)/(2*g) for u,v in zip(a,b)]
            def check(row,t,lock):
                d=vals(row,t)
                ref=vals(records[0],t) if lock else d
                def win(first):
                    i=max(range(first,3),key=lambda k:abs(ref[k]))
                    return .5+(d[i] if ref[i]>=0 else -d[i])
                return [win(0),win(1)]
            for fixed in (False,True):
                page.locator('#fixed' if fixed else '#best').check()
                for t in range(7):
                    page.locator('#task').select_option(str(t))
                    ui=page.evaluate("""()=>[...['full','omit','loss'].map(k=>parseFloat(el(k).textContent)),
                      Array.from(el('rows').children,x=>[parseFloat(x.querySelector('b').textContent),
                      ...['--b','--a'].map(k=>parseFloat(x.querySelector('.line').style.getPropertyValue(k)))])]""")
                    exact=[check(r,t,fixed) for r in records]
                    assert len(ui[-1])==10
                    for (gap,p1,p2),(a,b) in zip(ui[-1],exact):
                        assert abs(gap-100*(a-b))<.00501
                        assert abs(.5+.003*p1-a)+abs(.5+.003*p2-b)<1e-10
                        assert 0<=p1<=100 and 0<=p2<=100
                    a,b=[sum(x)/8 for x in zip(*exact[2:])]
                    assert max(abs(v-100*w) for v,w in zip(ui,[a,b,a-b]))<.00501
                    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
            phases=page.evaluate("""()=>Array.from({length:601},(_,k)=>{
                el('phase').value=k;el('phase').dispatchEvent(new Event('input'));
                return ['pair','mix','degree'].map(t=>parseFloat(el(t).textContent));
            })""")
            assert len(phases)==601
            for k,(a,b,d) in enumerate(phases):
                assert abs(a-50*(1+math.sqrt(.75)))<.000051
                assert d==k/10 and 87.5<=b<92.16
                x=b/50-1
                assert abs(16*x**3-9*x-1+math.cos(math.pi*k/600))<.00004
            assert not errors,errors
            page.close()
            print('Width',width,'checked 140 menu comparisons and 601 phases.',flush=True)
        browser.close()
print('R204 replay complete.')
