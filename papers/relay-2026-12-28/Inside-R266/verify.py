"""R266 offline replay. Lean mode requires the pinned Mathlib environment."""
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
reports={'Record':29}
for name,count in reports.items():lean_report(name,name+'266',count)
assert sum(reports.values())==29
print(len(expected.splitlines()),"files matched. 29 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('stay','beat','contact','twin','implementation','scale','three','meet','archive'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')
if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled266-') as tmp:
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
        lines=[l.split() for l in src.splitlines() if len(l.split())==10 and l.split()[1] in ('wide','vtx','vertex')]
        assert len(lines)==16
        return [[lines[i][0] if i<14 else 'Limit', *[list(map(float,row[2:7])) for row in lines[i:i+2]]] for i in range(0,16,2)]
    data=curve_data(read("twin.txt"))
    assert json.loads(read('index.html').split('const table=')[1].splitlines()[0])==data
    expected=[]
    g=np.array([.6,.8,.9])/np.sqrt(1-np.array([.6,.8,.9])**2)
    for j in range(0,591,5):
        v=j/1000
        p=v/np.sqrt(1-v*v)
        x=p/g
        R=(1+.15*g[0]*g[1]*x*x-.15*(g[0]+g[1])*x*p)/np.sqrt(1+p*p)
        K=2*v/(1+v)
        expected.append([j,float(2*np.sqrt(1-K)/(2-K)),*R.tolist()])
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
                    e(mode?'vertex':'wide').click()
                    for(let i=0;i<=180;i+=15){
                        for(let j=0;j<=180;j+=15){
                            set('first',i);set('second',j)
                            const k=Math.PI/180,s=(1+Math.cos(i*k)*Math.cos(j*k))/2
                            close('a',i);close('b',j);percent('keep',mode?s:1)
                            if(mode && s===0)ok(e('agreement').textContent==='No hits')
                            else percent('agreement',mode?1:s)
                        }
                    }
                    e('fair').click();percent('agreement',mode?1:.5);size()
                    e('opposite').click();percent('keep',mode?0:1);size()
                }
                for(const [i,u,x,y,z] of expected){
                    set('motion',i);close('speed',i/1000);close('unit',u*100)
                    close('rate1',x*100);close('rate2',y*100);close('rate3',z*100)
                }
                e('zero').click();close('speed',0);size()
                e('move').click();close('speed',.5);size()
                data.forEach(([name,w,v],i)=>{
                    const t=e('step'+i);t.click()
                    ok(t.getAttribute('aria-pressed')==='true' && t.textContent===name)
                    percent('mass',w[4]);percent('vertexMass',v[4])
                    for(const [a,b,c,d] of [w,v]){
                        const l=a+b+c+d,id=(b+c)?'W':'V'
                        percent('agree'+id,(a+d)/l);percent('mixed'+id,(b+c)/l)
                    }
                    size()
                })
                return total
            }""",[data,expected])
            assert not errors,errors
            print(f"Browser {width} px. {checks} layout and numerical checks passed.")
            page.close()
        browser.close()
print("R266 replay complete.")
