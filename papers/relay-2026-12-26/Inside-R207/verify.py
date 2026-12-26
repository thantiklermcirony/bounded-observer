"""R207 offline replay. Lean mode requires the pinned Mathlib environment."""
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
reports={'Readout':28,'Geometry':28,'Counts':7,'Room':6,'Bridge':3,'Kink':8,'Comb':9,'Slow':15}
for name,count in reports.items():lean_report(name,name,count)
assert sum(reports.values())==104
print(len(expected.splitlines()),"files matched. 104 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('angular','masks','packets','source','resolution','fringes','fixed','comb','slow'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled207-') as tmp:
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
                assert int(page.locator('#number').inner_text())==2**int(btn.get_attribute('data-val'))
            obs,chart=page.evaluate("""()=>{
              const out=[];
              for(let n=1;n<=32;n++)for(let k=0;k<=7;k++)for(let th of [0,51,180,243,360]){
                el('n').value=n;el('bins').value=k;el('theta').value=th;
                el(['n','bins','theta'][(n+k+th)%3]).dispatchEvent(new Event('input'));
                out.push([n,2**k,th,+el('explain').dataset.gain,...['px','py','success'].map(key=>+el(key).dataset.p),
                +el('dot').getAttribute('cx'),+el('dot').getAttribute('cy')]);
              }
              return [out,rows]
            }""")
            parsed=[[float(v) for v in row.split()[1:4]] for row in read('resolution.txt').splitlines()[4:14]]
            assert chart==parsed and len(chart)==10
            cache={}
            for n,b,t,g,px,py,p,cx,cy in obs:
                if (n,b) not in cache:
                    # Integrate signed density between all detector edges and sign flips.
                    cuts=sorted(set([j/b for j in range(b+1)]+[(2*j+1)/(4*n) for j in range(2*n)]))
                    m,w=[0.]*b,[0.]*b
                    for u,v in zip(cuts,cuts[1:]):
                        k=int(b*(u+v)/2)
                        mass=(v-u)*(4*(v*v+v*u+u*u)-6*(v+u)+3)
                        m[k]+=math.copysign(mass,math.cos(math.pi*n*(u+v)))
                        w[k]+=mass
                    off=sum(m)**2
                    cache[n,b]=(off,sum(x*x/y for x,y in zip(m,w))-off)
                off,gain=cache[n,b]
                r=math.radians(t)
                s=complex(math.cos(r),math.sin(r))
                z=off+gain*s.conjugate()
                assert abs(g-gain)<1e-10
                assert abs((2*px-1)+1j*(2*py-1)-z)<1e-10
                assert abs((cx-75)/63+1j*(75-cy)/63-z.conjugate())<1e-10
                assert abs(2*p-1-abs(z-(off+gain))/2)<1e-10
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
            assert not errors,errors
            page.close()
            print('Width',width,'checked',len(obs),'settings and',len(chart),'calibration rows.',flush=True)
        browser.close()
print('R207 replay complete.')
