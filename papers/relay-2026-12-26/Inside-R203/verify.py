"""R203 offline replay. Lean mode requires the pinned Mathlib environment."""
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
lean_report('Loop','Loop',7)
lean_report('Step','Step',6)
lean_report('Wedge','Wedge',8)
lean_report('Contact','Contact',7)
lean_report('Repeat','Repeat',5)
lean_report('Ports','Ports',5)
print(len(expected.splitlines()),"files matched. 38 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('geometry','orbit','labels','cost','charge','weak'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled203-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in ('Loop','Ports','Step','Wedge','Contact','Repeat'):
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
            for mode in ('cross','nested','same'):
                page.locator('[data-mode="'+mode+'"]').click()
                assert page.locator('[aria-pressed=true]').count()==1
                assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
                rows=page.evaluate("""()=> {
                    const result=[];
                    for(let a=10;a<=24;a++){
                        el('a').value=a;
                        el('a').dispatchEvent(new Event('input'));
                        for(let d=0;d<=90;d++){
                            el('theta').value=d;
                            el('theta').dispatchEvent(new Event('input'));
                            result.push([a,d,...render(),...['low','high','direct'].map(k=>Number(el(k).textContent)),
                                ...['near','far'].flatMap(k=>['cx','cy'].map(at=>Number(el(k).getAttribute(at))))]);
                        }
                    }
                    return result
                }""")
                assert len(rows)==1365
                for value,angle,low,high,one,two,direct,read1,read2,read3,*coords in rows:
                    a=value/10
                    y,z=math.cos(math.radians(angle)),math.sin(math.radians(angle))
                    def radial(ry,rz):return ((y/ry)**2+(z/rz)**2)**(-.5)
                    ra=radial(1 if mode=='nested' else a,1)
                    rb=radial(a,1) if mode=='same' else radial(1,a)
                    inner,outer=sorted([ra,rb])
                    # Along the flat tangent common to the two ellipses.
                    bound=outer
                    if mode=='cross' and math.atan(1/a**2)<=math.radians(angle)<=math.atan(a**2):
                        bound=math.sqrt(1+a*a)/(y+z)
                    expected=[inner,bound,ra,rb,outer,215+77*inner*y,215-77*inner*z,215+77*bound*y,215-77*bound*z]
                    observed=[low,high,one,two,direct,*coords]
                    assert len(observed)==len(expected)
                    assert max(abs(a-b) for a,b in zip(observed,expected))<1.e-10
                    assert max(abs(a-b) for a,b in zip([read1,read2,read3],[inner,bound,outer]))<5.01e-5
                    assert low<=direct+1.e-12 and direct<=high+1.e-12
            assert not errors,errors
            page.close()
            print('Width',width,'checked 4095 settings across all three models.',flush=True)
        browser.close()
print('R203 replay complete.')
