"""R202 offline replay. Lean mode requires the pinned Mathlib environment."""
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
lean_report('Average','Average',9)
lean_report('Ports','Ports',5)
lean_report('Joint','Joint',2)
print(len(expected.splitlines()),"files matched. 23 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('bands','rank','hidden','coulomb','signals'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled202-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in ('Loop','Average','Ports','Joint'):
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
            import math,cmath
            for mode in ('0','1','-0.5','none'):
                page.locator('[data-mode="'+mode+'"]').click()
                assert page.locator('[aria-pressed=true]').count()==1
                assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
                assert page.evaluate('render().slice(0,2)')==([1,0] if mode=='none' else [float(mode),1])
            rows=page.evaluate("""()=>{
                const results=[];
                for(let a=-20;a<=20;a++){
                    el('a').value=a;
                    for(let l=0;l<=20;l++){
                        el('l').value=l;el('l').dispatchEvent(new Event('input'));
                        const row=render();
                        results.push([a,l,...row,...['ratio','left','right'].map(x=>Number(el(x).textContent)),
                            ...[-.1,-.01,0,.1].flatMap(x=>band(x,row[0],row[1]))])
                    }
                }
                return results
            }""")
            def calc(x,a,l):
                h=cmath.sqrt(complex(-x,-0.0))
                D=a-x-1j-math.log((4-x)/(4+x))/math.pi+l*h*(1-2*cmath.atan(h/2)/math.pi)
                w=1/D
                return [w.imag,abs(w)**2,l*math.sqrt(max(0,x))*abs(w)**2]
            assert len(rows)==861
            for i,j,a,l,r,u,v,total,old,new,rs,us,vs,*other in rows:
                assert a==i/10 and l==j/10
                c=l/(a-1j)**2
                want=[abs(c),-c.imag,c.real]
                assert max(abs(x-y) for x,y in zip((r,u,v),want))<1e-12
                assert max(abs(x-y) for x,y in zip((rs,us,vs),want))<5.01e-5
                bands=[t for x in (.01,-.1,-.01,0.,.1) for t in calc(x,a,l)]
                assert len(bands)==len(other)+3
                assert max(abs(x-y) for x,y in zip([total,old,new]+other,bands))<1e-12
            assert not errors,errors
            page.close()
            print('Width',width,'checked 861 models at five energies plus four presets.',flush=True)
        browser.close()
print('R202 replay complete.')
