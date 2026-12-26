"""R235 offline replay. Lean mode requires the pinned Mathlib environment."""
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
for name,count in reports.items():lean_report(name,name+'235',count)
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
    for name in ('clocks','transport','inversion','sampling','device','force'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled235-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in reports:
            run(['lean','-j4','-DwarningAsError=true','-o',str(Path(tmp)/(name+'.olean')),name+'.lean'],name+'-log.txt')


for link in re.findall(r'href="([^"]+)"',read("index.html")):
    assert (root/link).is_file() and (root/link).resolve().is_relative_to(root)
for p in root.glob("*.md"):
    cols=None
    for line in read(p).splitlines():
        if line.startswith('|'):
            if cols is None:cols=line.count('|')
            assert cols==line.count('|'),(p,line)
        else:cols=None
print("Local links match.",flush=True)
if opt.browser:
    from math import pi,asinh,sqrt
    import runpy
    from playwright.sync_api import sync_playwright
    response=runpy.run_path(str(root/'clocks.py'))['response']
    with sync_playwright() as pl:
        browser=pl.chromium.launch(executable_path=opt.browser,headless=True)
        for width in (320,390,800,1280):
            page=browser.new_page(viewport={'width':width,'height':860})
            errors=[]
            page.on('pageerror',lambda exc:errors.append(str(exc)))
            page.goto((root/'index.html').as_uri())
            output=page.evaluate("""()=>{
              const q=id=>document.getElementById(id),txt=id=>q(id).textContent;
              let rows=[],buttons=[];
              for(const id of ['whole','short','fast','reset']){
                q(id).click();buttons.push([+txt('n'),+txt('k'),q('compare').dataset.low])
              }
              document.querySelector('details').open=true;
              for(const n of [4,6,9,10])for(const a of [0,35,100])
                for(const k of [1,4,8,16,21,24])for(const f of [0,75,270]){
                    q('freq').value=n;q('length').value=k;q('power').value=a;
                    q('phase').value=f;q('precision').selectedIndex=(n+k+f)%4;
                    q('phase').dispatchEvent(new Event('input'));
                    rows.push([n,a,k,f,+q('precision').value,...['n','c','k','gap','source',
                      'raw','scaled','ell','radius'].map(id=>+txt(id)),q('compare').dataset.low,
                      document.documentElement.scrollWidth, q('trace').querySelectorAll('path').length])
                }
              return {rows,buttons}
            }""")
            assert output['buttons']==[[64,1,'true'],[64,.25,'false'],[1024,.25,'true'],[64,.25,'false']]
            assert len(output['rows'])==216
            for power,a,w,d,noise,n,c,k,gap,energy,raw,scaled,ell,radius,low,px,paths in output['rows']:
                assert px<=width and paths==4
                assert n==2**power and k==w/16 and c==a/100
                assert abs(gap-c*c)<1e-10 and abs(energy+c*c-1)<1e-10
                assert abs(radius-asinh(c/n))<=.0000051
                assert abs(ell-sqrt(2)*pi*k/n)<5.1e-8
                y,z,_=response(n,c,k,d*pi/180,1024)
                for t,b in [(raw,y),(scaled,z)]:
                    tol=5.01e-8 if abs(b)>=1e-4 else 5.1e-5*abs(b)+2e-11
                    assert abs(t-b)<=tol,(t,b,tol)
                assert (abs(y)<=4*noise)==(low=='true')
            assert not errors,errors
            print("Browser",width,"px. 216 clock and phase settings, four presets passed.",flush=True)
            page.close()
        browser.close()
print("R235 replay complete.")
