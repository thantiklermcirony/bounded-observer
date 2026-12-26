"""R214 offline replay. Lean mode requires the pinned Mathlib environment."""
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
reports={'Eliminate':16,'Recover':12,'Gauge':16,'Power':15,'Sampling':9}
for name,count in reports.items():lean_report(name,name+'214',count)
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
    for name in ('jets','mimic','weak','chain','alias'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled214-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in reports:
            run(['lean','-j4','-DwarningAsError=true','-o',str(Path(tmp)/(name+'.olean')),name+'.lean'],name+'-log.txt')


if opt.browser:
    from playwright.sync_api import sync_playwright
    import math,numpy as np
    from chain import directions
    with sync_playwright() as pl:
        browser=pl.chromium.launch(executable_path=str(Path(opt.browser).resolve()),headless=True)
        for width in (320,390,800,1280):
            page=browser.new_page(viewport={'width':width,'height':920})
            errors=[]
            page.on('pageerror',lambda e:errors.append(str(e)))
            page.goto((root/'index.html').as_uri())
            for link in page.locator('a').all():
                assert (root/link.get_attribute('href')).is_file()
            assert page.evaluate("document.documentElement.scrollWidth<=window.innerWidth")
            assert page.locator('#result').inner_text()=='0.108889'
            page.locator('#labels button').first.click()
            assert page.locator('#result').inner_text()=='0.000000'
            page.locator('#scales button').last.click()
            assert page.evaluate('scale')==3
            page.locator('#reset').click()
            assert page.evaluate('scale===1&&dir===5')
            grid=page.evaluate("""()=>{
                let data=[];
                for(let i=-80;i<=80;i+=5)for(let d=0;d<6;d++)for(let s=1;s<=3;s++){
                    const modes=spectrum(d,s,i/100);
                    data.push([i/100,d,s,score(d,i/100),roots(modes),[.4,2.8,8.3,12].map(t=>signal(modes,t))]);
                }
                return data;
            }""")
            assert len(grid)==594
            for t,d,s,score,roots,sig in grid:
                k=np.array(directions[d])*s
                a=np.dot([.12,-.08,.10],k)
                L=np.array([[2.,.8,0],[.8,3.,.7],[0,.7,4.+2*t*k[1]*k[2]]])+np.eye(3)*np.dot(k,k)
                ev,U=np.linalg.eigh(L)
                f=np.sqrt(ev+a*a/4)
                ref=np.sort(np.r_[a/2-f,a/2+f])
                assert np.max(abs(ref-roots))<1e-9
                for x,r in zip([.4,2.8,8.3,12],sig):
                    assert abs(math.cos(a*x/2)*np.sum(U[0]**2*np.sin(f*x)/f)-r)<1e-9
                assert abs(score-(8*t*t/9 if d==5 else 0))<1e-9
            cells=set()
            for i in range(6):
                page.locator('#pairs button').nth(i).click()
                u,v=page.evaluate('[+el("c1").textContent,+el("c2").textContent]')
                freq=[-1-math.sqrt(2),-math.sqrt(2),-1,1,math.sqrt(2),1+math.sqrt(2)][i]
                assert abs((freq-u)-round(freq-u))<=.00005001
                assert abs(freq/math.sqrt(2)-v-round(freq/math.sqrt(2)-v))<=.00005001
                cells.add((u,v))
                assert page.evaluate("document.documentElement.scrollWidth<=window.innerWidth")
            assert len(cells)==6 and len({x for x,y in cells})==len({y for x,y in cells})==3
            assert not errors,errors
            page.close()
            print(width,'px matched. 594 spectra, traces and scores. Six frequency pairs.',flush=True)
        browser.close()
print('R214 replay complete.')
