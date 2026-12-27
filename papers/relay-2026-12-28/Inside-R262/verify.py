"""R262 offline replay. Lean mode requires the pinned Mathlib environment."""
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
for name,count in reports.items():lean_report(name,name+'262',count)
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
    for name in ('spectrum','timecurve','optimum','deadline','source','ratio','shots'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')
if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled262-') as tmp:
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
    from math import pi,sqrt
    import numpy as np,json
    from spectrum import probs
    from deadline import short
    from ratio import closed,residual
    grid=json.loads(read('index.html').split('const table=')[1].splitlines()[0])
    data=[]
    for L in range(4,33,4):
        G=[(float(probs(i/1000,L,288)[0]),float(np.linalg.svd(short(L,i/1000),compute_uv=False)[-1]**2)) for i in range(501,1000)]+[(0.,0.)]
        assert np.allclose(grid[L//4-1],G,rtol=1e-8,atol=0.)
        data.append([[list(map(int,np.argmax(G,axis=0)))],[[int(j),*G[j]] for j in sorted(set(range(0,500,17))|{499,498,438,*np.argmax(G,axis=0)})]])
    expected=[]
    for flip in (False,True):
        for j in range(10,100):
            d,f=[closed(j/100,l,flip) for l in (2,3)]
            expected.append([flip,j,d,f,f*(1-d)/d/(1-f),residual(d,f)])
    print('4000 grid entries checked.',flush=True)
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
                function pct(id,v){ok(Math.abs(parseFloat(e(id).textContent)-100*v)<=Math.abs(v)*.00056+1.e-100)}
                for(const [flip,i,d,f,r,R] of expected){
                   e(flip?'changed':'same').click();set('coin',i)
                   close('d2',d,.0000051);close('d3',f,.0000051)
                   close('res',R,.00000051);close('ratio',r,.00000051)
                   if(i%20===0)size()
                }
                for(let j=0;j<8;j++){
                  const [[b],rows]=data[j]
                  set('distance',4*(j+1));close('L',4*(j+1))
                  for(let [k,u,v] of rows){
                     set('speed',501+k);pct('life',u);pct('fast',v)
                     close('choice',(501+k)/1000)
                  }
                  for(let k=0;k<2;k++){e(k?'early':'lifetime').click();close('choice',(501+b[k])/1000);size()}
                }
                for(let l=10;l<=100;l++){
                  set('length',l);close('earliest',2*l)
                  close('half',Math.round(2.04938237*l**3))
                  ok(Math.abs(parseFloat(e('floor').textContent)*32*Math.PI*Math.sqrt(3)*l**5/7-1)<.000006)
                }
                size()
                return total
            }""",[data,expected])
            assert not errors,errors
            print(f"Browser {width} px. {checks} layout and numerical checks passed.")
            page.close()
        browser.close()
print("R262 replay complete.")
