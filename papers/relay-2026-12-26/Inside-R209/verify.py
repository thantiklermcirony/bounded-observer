"""R209 offline replay. Lean mode requires the pinned Mathlib environment."""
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
reports={'Capacity':11,'Filter':13,'Fusion':13,'Memory':6,'Twelve':7,'Reference':6}
for name,count in reports.items():lean_report(name,name if name=='Twelve' else name+'209',count)
assert sum(reports.values())==56
print(len(expected.splitlines()),"files matched. 56 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('capacity','clock','fusion','memory','states','flux','stress'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled209-') as tmp:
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
                href=link.get_attribute('href')
                if href.startswith('#'):
                    assert page.locator(href).count()==1
                else:
                    assert (root/href).is_file()
            import csv,math
            import numpy as np
            assert page.evaluate("document.documentElement.scrollWidth<=window.innerWidth")
            for i,expected_label in enumerate(["Only addition passes","Both tests pass","Addition fails"]):
                page.locator("[data-xy]").nth(i).click()
                assert page.locator("#decision").inner_text()==expected_label
            page.locator('#map').click()
            assert abs(float(page.locator('#x').inner_text())-2.91)<.04
            for i,t in enumerate([4.,32.,512.]):
                page.locator("[data-t]").nth(i).click()
                assert float(page.locator("#time").inner_text())==t
            m,pts,tests,samples=page.evaluate("""()=>{
              const t=[],s=[],vals=ids=>ids.map(id=>+el(id).dataset.value);
              for(let i=0;i<=20;i++)for(let j=0;j<=25;j++){
                 put(1.5+i*.15,.5+.2*j);t.push(vals(['x','y','slack','rate']));
              }
              for(let i=0;i<=20;i++)for(let j=0;j<=18;j++){
                 el('s').value=j/2;el('leak').value=i;el('leak').dispatchEvent(new Event('input'));
                 s.push(vals(['time','ppm','clean','mixed']));
              }
              const polys=Array.from(el('map').querySelectorAll('polygon'),p=>
                 Array.from(p.points,v=>[1.5+(v.x-48)/136,.5+(297-v.y)/56]));
              return [known,polys,t,s]
            }""")
            row=next(r for r in csv.DictReader(read('TableB2.csv').splitlines()) if r['N']=='12')
            assert m==[0,1]+[float(row['root'+i])**2 for i in '234']
            def reference(x,y):
                z=np.r_[m,x,y,x,m[:0:-1]]
                assert len(z)==12
                ij=np.arange(1,12)
                slack=(z[ij,None]+z[ij]-z[(ij[:,None]+ij)%12]).min()
                rate=(-np.fft.fft(z).real[1:]/12).min()
                return np.array([slack,rate])
            assert len(tests)==546 and len(samples)==399
            assert len(pts)==2
            for j,P in enumerate(pts):
                assert len(P)>=3
                assert all(min(reference(x,y)[:j+1])>=-1.e-6 for x,y in P)
            checked=[0,0]
            for x,y,slack,rate in tests:
                res=reference(x,y)
                assert max(abs(res-[slack,rate]))<1e-10
                for j,P in enumerate(pts):
                    poly=np.array(P)
                    poly=poly[np.linalg.norm(poly-np.roll(poly,1,axis=0),axis=1)>1e-7]
                    u,v=(poly-[x,y]).T
                    cross=u*np.roll(v,-1)-v*np.roll(u,-1)
                    if min(abs(cross))>1e-6:
                        checked[j]+=1
                        inside=min(cross)>0 or max(cross)<0
                        assert inside==(min(res[:j+1])>=0)
            assert min(checked)>500
            for t,p,s,b in samples:
                a=-t-2.3*math.log1p(t)
                log=np.logaddexp(math.log1p(-p)+a,math.log(p)-1.5*math.log1p(t)) if p else a
                assert abs(s+a/t)<1.e-10 and abs(b+log/t)<1.e-10
            bounds=page.evaluate("""()=>{
              const res=[];
              for(let h=20;h<=80;h+=2)for(let i=0;i<=80;i+=2){
                el('precision').value=i/20;el('radius').value=h/20;
                el('radius').dispatchEvent(new Event('input'));
                res.push([h,i,parseFloat(el('roomCeil').textContent.slice(2)),el('roomText').textContent.includes('separate.')]);
              }
              el('precision').value='3';el('radius').value='2';el('compensate').click();
              if (+el('radius').value!==3) throw Error('scale');
              el('fixed').click();
              if (+el('radius').value!==1) throw Error('fixed');
              return res;
            }""")
            assert len(bounds)==1271
            from math import sqrt,pi,exp
            for h,i,c,sep in bounds:
                x=2*10**((h-i)/20-1)
                d,j,g=map(sqrt,[52*pi/15,32*pi/7,28*pi/3])
                n=sqrt(x)*(d+2*x*j)+sqrt(d*(g+x*d))+x*sqrt(2*j*d)
                v=min(1,x*x*n*n/(4*pi*pi))
                assert v*100*(1-1e-12)<=c<=v*100*1.001001
                assert sep==(v<(1-pi**2/75)/exp(1))
            assert page.evaluate("document.documentElement.scrollWidth<=window.innerWidth")
            assert not errors,errors
            page.close()
            print(width,'px matched. Controls, polygon vertices, 546 tension pairs, 399 clock comparisons and 1271 room bounds checked.',flush=True)
        browser.close()
print('R209 replay complete.')
