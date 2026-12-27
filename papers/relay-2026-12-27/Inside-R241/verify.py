"""R241 offline replay. Lean mode requires the pinned Mathlib environment."""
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
reports={'Record':15}
for name,count in reports.items():lean_report(name,name+'241',count)
assert sum(reports.values())==15
print(len(expected.splitlines()),"files matched. 15 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('apparatus','prefix','quantum','cones','crossing','smooth','calibration'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled241-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in reports:
            run(['lean','-j4','-DwarningAsError=true','-o',str(Path(tmp)/(name+'.olean')),name+'.lean'],name+'-log.txt')


for link in re.findall(r'href="([^"]+)"',read("index.html")):
    if link.startswith('#'):
        assert ('id="'+link[1:]+'"') in read("index.html")
        continue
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
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pl:
        browser=pl.chromium.launch(executable_path=opt.browser,headless=True)
        for width in (320,390,800,1280):
            page=browser.new_page(viewport={'width':width,'height':920})
            errors=[]
            page.on('pageerror',lambda e:errors.append(str(e)))
            page.goto((root/'index.html').as_uri())
            checks=page.evaluate("""() => {
                const el=id=>document.getElementById(id)
                let n=0
                function ok(condition){if(!condition)throw Error("Assertion "+n);n++}
                function close(id,value,eps=.00051){ok(Math.abs(Number(el(id).textContent)-value)<=eps)}
                function set(id,i){el(id).value=i;el(id).dispatchEvent(new Event('input'))}
                function size(){
                   ok(document.documentElement.scrollWidth<=innerWidth)
                   for(const element of document.querySelectorAll('button,.data div,nav,label,h1,h2,section')){
                       ok(element.scrollWidth<=element.clientWidth+1)
                   }
                }
                size()
                for(const b of document.querySelectorAll('button')){
                    b.click()
                    const a=Object.keys(b.dataset)[0]
                    ok(el(a).value===b.dataset[a])
                    size()
                }
                for(let i=0;i<=90;i++){
                  set('angle',i)
                  close('split',(1-Math.cos(i*Math.PI/45))/2)
                  ok(Math.abs(Number(el('point').getAttribute('cx'))-(36+3.9*i))<1e-6)
                }
                for(let i=5;i<=95;i++){
                  set('load',i)
                  let r=(100-i)/(100+i)
                  for(const [id,v] of [['st',[r,1]],['ss',[r*r,1]],['sd',[r,r]]]){
                     const a=el(id).textContent.split(' · ').map(Number)
                     ok(v.every((j,l)=>Math.abs(a[l]-j)<.00051))
                  }
                }
                for(let i=4;i<=80;i++){
                  set('duration',i)
                  let a=1/i-.5/i**2,m=4/(3*Math.PI**2)*(1-8/(i*Math.PI))**2
                  close('adv',a,.0000051);close('need',m,.0000051)
                  close('pass',.5-1/(6*i*i),.0000051)
                  close('goodfloor',2/(3*Math.PI**2)*(1-4/(i*Math.PI))**2,.0000051)
                  ok(el('verdict').classList.contains('fail')===(a<m))
                }
                for(let i=1;i<=95;i++){
                  set('speed',i)
                  let c=i/100
                  close('x',2*c/(1-c*c));close('h',(1+c*c)/(1-c*c))
                  close('total',(1+c)/(1-c))
                }
                size()
                for(let i=0;i<=100;i++){
                  set('coupling',i)
                  close('phase',i/100);close('swap',1-i/100);close('perp',Math.sqrt(1-i/100))
                  ok(el('mnote').classList.contains('fail')===(i===0||i===100))
                }
                size()
                return n
            }""")
            assert not errors,errors
            print(f"Browser {width} px. {checks} layout and numerical checks passed.")
            page.close()
        browser.close()
print("R241 replay complete.")
