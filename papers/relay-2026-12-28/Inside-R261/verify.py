"""R261 offline replay. Lean mode requires the pinned Mathlib environment."""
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
reports={'Record':26}
for name,count in reports.items():lean_report(name,name+'261',count)
assert sum(reports.values())==26
print(len(expected.splitlines()),"files matched. 26 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('walk','moments','circle','ports','feedback'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')
if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled261-') as tmp:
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
            from math import ceil,expm1,log,log1p,sin,pi
            from circle import branch,values
            z,w=branch(16384)
            data=[(values(z,w,L)[0]/16.**L).tolist() for L in range(1,17)]
            expected=[[10**m,sin(pi/(2*10**m))**2,-100*expm1(10**m*log1p(-sin(pi/(2*10**m))**2))] for m in range(1,7)]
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
                function rel(id,v,eps=6e-6){ok(Math.abs(parseFloat(e(id).textContent)/v-1)<eps)}
                for(let j=0;j<16;j++){
                  set('depth',j+1)
                  const [lo,hi]=data[j]
                  close('dep',j+1);close('tick',2*(j+1));close('factor',hi/lo,.051)
                  rel('low',lo);rel('worst',lo);rel('best',hi);rel('bound',4*16**(-j-1))
                  ok(document.querySelectorAll('#chart circle').length===3);size()
                }
                for(let k=1;k<=12;k++){
                  set('modes',k);close('k',k)
                  const t=Math.ceil(-k*Math.log(20)/Math.log1p(-.01))
                  close('need',t)
                  for(const n of [0,k-1,k,k+1,t-1,t,3000,4000]){
                    set('count',n);close('n',n)
                    close('transfer',n<k?0:-100*Math.expm1(n*Math.log1p(-.01)/k),.0000051)
                    ok(parseFloat(e('fill').style.width)<=100)
                  }
                  for(let [id,n] of [['few',k-1],['before',t-1],['first',t]]){
                    e(id).click();close('n',n);size()
                  }
                }
                for(let i=1;i<=6;i++){
                  const [n,p,x]=expected[i-1]
                  set('power',i);close('loops',n);rel('isolated',p,.000051)
                  close('independent',x,.000000051);size()
                }
                return total
            }""",[data,expected])
            assert not errors,errors
            print(f"Browser {width} px. {checks} layout and numerical checks passed.")
            page.close()
        browser.close()
print("R261 replay complete.")
