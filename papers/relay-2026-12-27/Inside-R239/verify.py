"""R239 offline replay. Lean mode requires the pinned Mathlib environment."""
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
reports={'Record':41}
for name,count in reports.items():lean_report(name,name+'239',count)
assert sum(reports.values())==41
print(len(expected.splitlines()),"files matched. 41 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('geometry','forms','shear','turns','limits','memory','control','network','delay'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled239-') as tmp:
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
    import math
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pl:
        browser=pl.chromium.launch(executable_path=opt.browser,headless=True)
        for width in (320,390,800,1280):
            page=browser.new_page(viewport={'width':width,'height':920})
            errors=[]
            page.on('pageerror',lambda e:errors.append(str(e)))
            page.goto((root/'index.html').as_uri())
            checks=page.evaluate("""() => {
                let r=id=>document.getElementById(id), n=id=>parseFloat(r(id).textContent), count=0;
                const set=(id,v)=>{r(id).value=v;r(id).dispatchEvent(new Event('input'))}
                const ok=(v)=>{if(!v)throw Error('test '+count);count++}
                const fits=()=>ok(document.documentElement.scrollWidth<=innerWidth)
                for(const id of ['baseline','shapeOnly','rateOnly']){r(id).click();fits()}
                for(let a=50;a<=150;a+=5)for(let b=-50;b<=50;b+=5){
                    set('rate',a);set('stretch',b)
                    ok(n('sVal')==(a-100)/100&&n('mVal')==b/100&&n('bVal')===0)
                }
                for(let g=0;g<=100;g++){
                    set('amp',g);
                    ok(Math.abs(n('speed')-(Math.sqrt(4+g*g/1e4)+g/100)/2)<5.01e-6)
                    ok(Math.abs(n('growth')-g/Math.sqrt(1e4+g*g))<5.01e-6)
                }
                for(let a=60;a<=140;a++){
                    set('gain',a)
                    for(let k=0;k<2;k++){
                        for(const late of [false,true]){
                            r(late?'late':'early').click()
                            const p=100*Math.sin(a/100*Math.PI/4*(late?(k?0:2):1))**2
                            ok(Math.abs(n('pop')-p)<.000501)
                            r('both').click()
                            ok(Math.abs(n('pop')-p)<.000501)
                        }
                        r('flip').click()
                    }
                }
                fits()
                return count
            }""")
            assert checks==1295 and not errors,(checks,errors)
            page.close()
            print('Browser',width,'px.',checks,'layout and numerical checks passed.')
        browser.close()
print("R239 replay complete.")
