"""R233 offline replay. Lean mode requires the pinned Mathlib environment."""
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
reports={'Record':20}
for name,count in reports.items():lean_report(name,name+'233',count)
assert sum(reports.values())==20
print(len(expected.splitlines()),"files matched. 20 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('intrinsic','geometry','clock','light','expansion','density','bridge'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled233-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in reports:
            run(['lean','-j4','-DwarningAsError=true','-o',str(Path(tmp)/(name+'.olean')),name+'.lean'],name+'-log.txt')

def plot_data():
    from fractions import Fraction as F
    lo,hi=map(F,read('geometry.txt').splitlines()[1].split()[-2:])
    assert lo==-18*F(1,200000)/F(2,5)**2 and hi==43*F(1,200000)/F(2,5)**2
    return {'min':float(lo),'max':float(hi)}
import json
embedded=json.loads(read('index.html').split('id="data" type="application/json">')[1].split('</script>')[0])
assert embedded==plot_data()
for link in re.findall(r'href="([^"]+)"',read("index.html")):
    assert (root/link).is_file() and (root/link).resolve().is_relative_to(root)
print("Figure constants and links match.")
if opt.browser:
    import math
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pl:
        browser=pl.chromium.launch(executable_path=opt.browser,headless=True)
        for width in (320,390,800,1280):
            page=browser.new_page(viewport={'width':width,'height':860})
            errors=[]
            page.on('pageerror',lambda exc:errors.append(str(exc)))
            page.goto((root/'index.html').as_uri())
            output=page.evaluate("""()=>{
              const q=id=>document.getElementById(id), txt=id=>q(id).textContent;
              const w=()=>document.documentElement.scrollWidth;
              let links=[],press=[],buttons=[];
              for(const id of ['flat','trick','neg']){
                q(id).click();buttons.push([+q('curve').value,txt('verdict')]);
              }
              for(const m of [false,true])for(const c of [false,true]){
                q('center').checked=c;q('mode').checked=m;
                for(let i=-80;i<=80;i++){
                  q('curve').value=i;q('curve').dispatchEvent(new Event('input'));
                  links.push([m,c,i,+txt('side'),txt('rad'),+txt('ratio').split(' ')[0],
                    q('verdict').dataset.warn,q('mid').classList.contains('muted'),w()]);
                }
              }
              for(let j=0;j<6;j++){
                q('component').selectedIndex=j;
                for(let d=-50;d<=50;d++){
                  q('stress').value=d;q('stress').dispatchEvent(new Event('input'));
                  press.push([j,d,+txt('energy'),Array.from(q('weight').querySelectorAll('b')).map(t=>+t.textContent),w()]);
                }
              }
              return {links,press,buttons}
            }""")
            assert [v[0] for v in output['buttons']]==[0,64,-64]
            assert output['buttons'][0][1].startswith('All ten')
            assert all(i[1].startswith('At least') for i in output['buttons'][1:])
            assert len(output['links'])==644 and len(output['press'])==606
            for m,c,i,sd,rad,ratio,warn,hidden,w in output['links']:
                assert w<=width and hidden!=c
                k=i/16384
                a=math.sqrt(abs(k))
                j=.4*a
                R=.4
                S=.4*math.sqrt(2)
                if m and k>0:
                    # recover radius from centre projection, independently of the page formula
                    co=(1+2*math.cos(j*math.sqrt(2))+math.cos(2*j))/4
                    R=math.acos(math.sqrt(co))/a
                elif k>0:S=math.acos(math.cos(j)**2)/a
                elif k<0:S=math.acosh(math.cosh(j)**2)/a
                assert abs(S-sd)<6e-10
                if c:assert abs(R-float(rad))<6e-10
                else:assert rad=='Off'
                dx=max(abs(.4-R) if c else 0,abs(S-.4*math.sqrt(2)))
                assert abs(dx/2e-6-ratio)<0.00053
                assert (dx>2e-6)==(warn=='true')
                if c and dx<=2e-6:assert embedded["min"]<=k<=embedded["max"]
            for j,d,energy,weights,w in output['press']:
                assert w<=width and energy==12 and min(weights)>0 and abs(sum(weights)-12)<1e-9
                p,q,r,s,t,u,_=weights
                offsets=[(p+q+r+s)/2-2,(p+q+t+u)/2-2,(r+s+t+u)/2-2,(p-q)/2,(r-s)/2,(t-u)/2]
                for i,z in enumerate(offsets):assert abs(z-int(i==j)*d/100)<1e-8
            assert not errors,errors
            print("Browser",width,"px. 644 spatial layouts and 606 pressure substitutions passed.",flush=True)
            page.close()
        browser.close()
print("R233 replay complete.")
