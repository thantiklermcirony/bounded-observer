"""R234 offline replay. Lean mode requires the pinned Mathlib environment."""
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
reports={'Record':14}
for name,count in reports.items():lean_report(name,name+'234',count)
assert sum(reports.values())==14
print(len(expected.splitlines()),"files matched. 14 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('energy','stability','mode','ripples'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled234-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in reports:
            run(['lean','-j4','-DwarningAsError=true','-o',str(Path(tmp)/(name+'.olean')),name+'.lean'],name+'-log.txt')


from fractions import Fraction as Q
import json
line=next(line for line in read('ripples.txt').splitlines() if line.startswith('Exact limits'))
_,_,linear,squared,action=line.split()
assert (Q(linear),Q(squared),Q(action))==(0,Q(1,8),Q(1,864))
embedded=json.loads(read('index.html').split('id="data" type="application/json">')[1].split('</script>')[0])
assert embedded==dict(scale=.5,floor=float(Q(squared)),action=float(Q(action)))
for link in re.findall(r'href="([^"]+)"',read("index.html")):
    assert (root/link).is_file() and (root/link).resolve().is_relative_to(root)
print("Figure constants and links match.",flush=True)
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
              const q=id=>document.getElementById(id),txt=id=>q(id).textContent.split(' ').at(-1);
              const w=()=>document.documentElement.scrollWidth;
              let values=[],buttons=[];
              for(const id of ['broad','fine','match','reset']){
                q(id).click();buttons.push([+txt('nn'),+txt('kk')]);
              }
              for(const n of [1,2,3,5,8,15,21,32,53,64]){
                for(const a of [10,35,50,80]){
                  q('n').value=n;q('amp').value=a;
                  q('n').dispatchEvent(new Event('input'));
                  for(const [k,j] of [[n,3],[n,7],[n,11],[65-n,5],[1,9]]){
                    q('k').value=k;q('samples').value=j;
                    q('samples').dispatchEvent(new Event('input'));
                    values.push([+txt('nn'),+txt('aa'),+txt('kk'),+txt('count'),...['height','slope','sq','limit','target','approx','err'].map(id=>+txt(id)),w()]);
                  }
                }
              }
              return {values,buttons}
            }""")
            assert output['buttons']==[[1,5],[64,5],[64,64],[5,5]]
            assert len(output['values'])==200
            for n,a,k,m,h,sl,sq,floor,val,approx,err,px in output['values']:
                assert px<=width and abs(a/n/n-h)<5.01e-7 and abs(a/n-sl)<5.01e-7
                # Independent phase quadrature for the displayed energy.
                c=[math.cos(math.tau*i/256) for i in range(256)]
                mean=math.fsum(a*a*v*v/(1+a*v/n**2) for v in c)/256
                assert abs(mean-sq)<5.01e-7 and abs(a*a/2-floor)<5.01e-7
                target=a/(4*n) if k==n else 0.
                assert abs(target-val)<5.01e-7
                assert 0<=err-(a*math.pi/m+.0005)<1.0001e-6 and abs(approx-target)<err+5.1e-7
                # Recompute from the rounded stored slopes, allowing half-step ties.
                z=0.
                uncertainty=0.
                for j in range(m):
                    x=math.tau*j/m
                    slope=-1000*a*math.sin(n*x)/n
                    factor=(math.cos(k*math.tau*(j+1)/m)-math.cos(k*x))/(2000*k*math.tau)
                    z+=round(slope)*factor
                    if abs(abs(slope-round(slope))-.5)<1e-9: uncertainty+=abs(factor)
                assert abs(z-approx)<5.01e-7+uncertainty
            assert not errors,errors
            print("Browser",width,"px. 200 ripple, mask and decoder settings passed.",flush=True)
            page.close()
        browser.close()
print("R234 replay complete.")
