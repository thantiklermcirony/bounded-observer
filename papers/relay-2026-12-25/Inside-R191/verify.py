"""R191 offline replay. Lean mode requires the pinned Mathlib environment."""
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
lean_report('LoadLaw','LoadLaw',19)
print(len(expected.splitlines()),"files matched. 19 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('origins','compare','calibration','dial','field'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled191-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in ('LoadLaw',):
            run(['lean','-j4','-DwarningAsError=true','-o',str(Path(tmp)/(name+'.olean')),name+'.lean'],name+'-log.txt')

if opt.browser:
    import math
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        browser=p.chromium.launch(executable_path=str(Path(opt.browser).resolve()),headless=True)
        for width in (320,390,810,1280):
            page=browser.new_page(viewport={'width':width,'height':900})
            errors=[]
            page.on('pageerror',lambda e:errors.append(str(e)))
            page.goto((root/'index.html').as_uri())
            for link in page.locator('a').all():
                assert (root/link.get_attribute('href')).is_file()
            for a,t in [(0,'0.00%'),(90,'50.00%'),(45,'25.00%')]:
                page.locator('[data-angle="'+str(a)+'"]').click()
                assert page.locator('#average').inner_text()==t
            rows=page.evaluate('''() => {
              let frames=[];
              for(let m=2;m<=40;m++)for(let a of [0,7,45,90])for(let f of [1,67,90,180]){
                el("angle").value=a;el("phase").value=f;el("count").value=m;
                el("count").dispatchEvent(new Event("input"));
                if(document.documentElement.scrollWidth>innerWidth)throw Error("overflow");
                if(document.querySelectorAll("#chart rect").length!==m)throw Error("bars");
                frames.push([m,a,f,...["average","worst","limit"].map(k=>parseFloat(el(k).textContent))]);
              } return frames;
            }''')
            assert not errors and len(rows)==624,errors
            for m,a,f,u,w,h in rows:
                # Propagate a phase on a rotated rank-one projection.
                c,s=math.cos(math.radians(a)),math.sin(math.radians(a))
                p=[]
                for j in range(1,m+1):
                    z=complex(math.cos(math.radians(f*j)),math.sin(math.radians(f*j)))
                    pp=(abs(c*c+s*s*z-1)**2+2*abs(c*s*(1-z))**2+abs(s*s+c*c*z-z)**2)/8
                    p.append(100*pp)
                avg=sum(p)/m
                bound=min(100,avg*(3 if m<8 else 6*m*m/(m+1)/(2*m+1)))
                assert max(abs(u-avg),abs(w-max(p)),abs(h-bound))<.005001
            page.close()
        browser.close()
    print('624 simulated comparisons checked at each of four widths.')
print('PASS')
