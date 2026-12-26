"""R206 offline replay. Lean mode requires the pinned Mathlib environment."""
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
reports={'Arc':8,'Products':21,'Cost':17,'Energy':6,'Strategy':7,'Budgets':4,'Triples':5}
for name,count in reports.items():lean_report(name,name,count)
assert sum(reports.values())==68
print(len(expected.splitlines()),"files matched. 68 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('family','bound','energy','adaptive','storage','triples'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled206-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in reports:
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
            import math
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
            for btn in page.locator('button').all():
                btn.click()
                assert btn.get_attribute("data-val")==str(float(page.locator("#bt").inner_text()))
            E,S,P=page.evaluate("""()=>{
              function setval(id,v){const e=el(id);e.value=v;e.dispatchEvent(new Event('input'))}
              let E=[], S=[], P=[];
              for(let j=0;j<=1350;j+=1){
                setval('budget',j/1000);
                E.push(['reuse','parallel','hard'].map(k=>Number(el(k).dataset.p)));
              }
              for(let j=1;j<=64;j++){
                setval('passes',j);
                S.push(Number(el('stored').textContent));
              }
              for(let a of [.05,.4,1]) for(let k=1;k<=6;k++)
                for(let r of [.01,.18,.42,.73,1.2]) for(let b of [.05,.5,.83,1]){
                  setval('a',a);setval('k',k);setval('R',r);setval('b',b);
                  P.push([a,k,r,b,Number(el('copy').dataset.p),Number(el('interfere').dataset.p),
                    +el('bead').getAttribute('cx'),+el('bead').getAttribute('cy')]);
                }
              return [E,S,P]
            }""")
            def best(f,lo,hi):
                for _ in range(80):
                    a=(2*lo+hi)/3
                    b=(2*hi+lo)/3
                    if f(a)>f(b):hi=b
                    else:lo=a
                return f((lo+hi)/2)
            K=best(lambda s:2*math.sin(s)/math.sqrt(s),.1,math.pi/2)
            for j,probs in enumerate(E):
                x=j/1000
                def F(s):
                    q=min(.5,x/math.sqrt(s))
                    return 2*math.sqrt(q*(1-q))*math.sin(s)
                targets=[math.sqrt(1-max(0,1-K*x)**2),best(F,.001,math.pi/2),
                    math.sin(min(math.pi/2,x*x))]
                assert all(abs(2*p-1-d)<1e-9 for p,d in zip(probs,targets)),(j,probs,targets)
            for j,h in enumerate(S,1):
                assert abs(h-math.sqrt(math.pi/(2*j)))<.00000501
            for a,k,r,b,p,q,x,y in P:
                s=math.sinh(r)
                t=-(s-1j*a)/(s+1j*a)
                truth=1 if s>=a*math.tan(math.pi/(4*k)) else abs(1-1j*t**k)**2/4
                assert abs(p-truth)<1e-10
                z=((1-1j*b)/(1+1j*b))**2
                assert abs(q-abs(1+z)**2/4)<1e-10
                assert abs((x-66)/52+1j*(66-y)/52-z)<1e-10
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
            triples=page.evaluate('''()=>{
              const rows=[];
              for(let a of [.1,.5,1,2,10]){
                el('scale').value=a;
                for(let i=1;i<=150;i++){
                  el('gap').value=i/100;
                  el('gap').dispatchEvent(new Event('input'));
                  rows.push([a,i/100,+el('three').dataset.p]);
                }
              }
              return rows;
            }''')
            for a,r,p in triples:
                def phase(u):
                    t=math.sinh(u)
                    return ((t-1j*a)/(t+1j*a))**2
                z=2*math.asinh(math.sinh(r/2)*math.sqrt(1+2*math.cosh(r/2)**2))
                assert abs((2*p-1)-abs(phase(r)**2*phase(2*r)-phase(z)**2)/2)<1e-10
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
            assert not errors,errors
            page.close()
            print('Width',width,'checked',len(E),'budgets,',len(P),'readers and',len(S),'storage limits and',len(triples),'triples.',flush=True)
        browser.close()
print('R206 replay complete.')
