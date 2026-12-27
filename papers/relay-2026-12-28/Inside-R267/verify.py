"""R267 offline replay. Lean mode requires the pinned Mathlib environment."""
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
reports={'Record': 28, 'Record266': 29}
for name,count in reports.items():lean_report(name,(name+'267' if name=='Record' else name),count)
assert sum(reports.values())==57
print(len(expected.splitlines()),"files matched. 57 saved dependency reports including earlier sources. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('counts','parity','precision','cost','exchange','charge','noise','stay','beat','contact','twin','implementation','scale','three','meet','archive'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')
if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled267-') as tmp:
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
    import numpy as np,json
    def curve_data(src):
        tab=[l.split() for l in src.splitlines() if len(l.split())==9 and l.split()[0].isdigit()]
        assert len(tab)==10
        return [[*map(int,l[:4]),*map(float,l[-2:])] for l in tab]
    from counts import walk, measurements, one
    data=curve_data(read("precision.txt"))
    assert json.loads(read('index.html').split('const table=')[1].splitlines()[0])==data
    expected=[]
    U=walk(.6,.3,np.pi/4)
    for i in range(91):
        a,b=[walk(.8,.15,sg*i*np.pi/180) for sg in (1,-1)]
        expected.append([i,*map(float,measurements(a)),float(one(U,a)),float(one(U,b))])
    with sync_playwright() as pl:
        browser=pl.chromium.launch(executable_path=opt.browser,headless=True)
        for width in (320,390,800,1280):
            page=browser.new_page(viewport={'width':width,'height':920})
            errors=[]
            page.on('pageerror',lambda e:errors.append(str(e)))
            page.goto((root/'index.html').as_uri())
            checks=page.evaluate("""([data,expected]) => {
                const e=id=>document.getElementById(id)
                let total=0
                function ok(condition){if(!condition)throw Error("Assertion "+total);total++}
                function close(id,value,eps=.000051){ok(Math.abs(parseFloat(e(id).textContent)-value)<=eps)}
                function set(id,i){e(id).value=i;e(id).dispatchEvent(new Event('input'))}
                function size(){
                    ok(document.documentElement.scrollWidth<=innerWidth)
                    for(const t of document.querySelectorAll('button,.metrics div,nav,label,h1,h2,section,output')){
                      ok(t.scrollWidth<=t.clientWidth+1)
                    }
                }
                size()
                function percent(id,x){close(id,x*100,.00051)}
                for(const mode of [0,1]){
                    e(mode?'minus':'plus').click()
                    for(const [i,p,f,o,u,v] of expected){
                        set('angle',i);close('degrees',i);percent('stay',p)
                        percent('far',f);percent('odd',o);percent('jointp',mode?v:u)
                        if(i%15===0)size()
                    }
                }
                for(let j=0;j<=590;j+=10){
                    set('speed',j);let v=j/1000,t=2/(v+.52),x=v*t-1
                    let a=Math.sqrt(t*t-(x+1)**2)
                    close('v',v);close('elapsed',a);close('rate',a/t);close('time',t)
                    for(let i=0;i<=400;i+=20){
                        set('strength',i);close('scale',i/200)
                        percent('kept',(1+Math.cos(Math.PI*i*a/200))/2)
                    }
                }
                e('rest').click();close('v',0);size()
                e('ray').click();close('v',.48);close('scale',.5);size()
                data.forEach(([l,a,b,c,p,q],j)=>{
                    set('level',j);close('L',l);percent('distinction',q)
                    for(const [id,n] of [['solo',a],['pair',b],['long',c]]){
                        ok(e(id).textContent===n.toLocaleString('en-US'))
                    }
                    size()
                })
                return total
            }""",[data,expected])
            assert not errors,errors
            print(f"Browser {width} px. {checks} layout and numerical checks passed.")
            page.close()
        browser.close()
print("R267 replay complete.")
