"""R265 offline replay. Lean mode requires the pinned Mathlib environment."""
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
reports={'Record':37}
for name,count in reports.items():lean_report(name,name+'265',count)
assert sum(reports.values())==37
print(len(expected.splitlines()),"files matched. 37 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('common','ports','wind','readout','stability','phase','axes','sectors','meet','archive'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')
if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled265-') as tmp:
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
    from sectors import data as load_data,values
    from math import comb
    g,b=load_data()
    ref=[(float(l.split()[1])+float(l.split()[2]))/2 for l in read("reference.txt").split("best subset.")[1].split("Independent delivery")[0].strip().splitlines()]
    chk=json.loads(read('index.html').split('const table=')[1].splitlines()[0])
    for row,a,u in zip(chk,[g,ref],[b[-1],b[0]]):
        assert np.max(abs(np.array(row[0])-a))<1e-8 and abs(row[1]-np.mean(u))<1e-8
    data=[]
    expected=[]
    for i in range(0,10001,100):
        q=i/10000
        x,y,z=values(g,b,q)
        w=sum(comb(7,k)*q**k*(1-q)**(7-k)*m for k,m in enumerate(ref))
        expected.append([i,*map(float,[x,y,w,z])])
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
                    e(mode?'matched':'hidden').click()
                    for(const [i,a,b,x,y] of expected){
                        set('delivery',i);percent('prob',i/10000);percent('ind',mode?x:a);percent('com',mode?y:b)
                        if(i%1000===0)size()
                    }
                    e('example').click();percent('prob',8/9)
                    e('certain').click();percent('prob',1);size()
                    e(mode?'follow':'freeze').click()
                    for(let i=0;i<=180;i+=3){
                        set('phase',i);set('angle',i)
                        let x=i*Math.PI/180,f=mode?1:.5+Math.hypot(1+2*Math.cos(x),2*Math.sin(x))/6
                        percent('bell',f);percent('overall',f/3)
                        const c=Math.cos(x/2)**2
                        percent('equal',Math.max(c,(1-c)/2));percent('independent',Math.max(c,1-c)/2)
                    }
                    size()
                }
                for(let j=0;j<=5;j++){
                    set('budget',j);close('messages',2**j)
                    let x=Math.PI/2**j;percent('floor',.5+.5*Math.sin(x)/x);size()
                }
                for(let n=6;n<=64;n+=2){
                    set('size',n);close('sites',n)
                    ok(e('earliest').textContent.endsWith(' '+(n/2+1)))
                    for(let a=0;a<=360;a+=45){
                        set('winding',a);percent('loop',Math.pow((n-1)/n,n-1)*Math.sin((180+a)*Math.PI/360)**2/n)
                    }
                }
                size();return total
            }""",[data,expected])
            assert not errors,errors
            print(f"Browser {width} px. {checks} layout and numerical checks passed.")
            page.close()
        browser.close()
print("R265 replay complete.")
