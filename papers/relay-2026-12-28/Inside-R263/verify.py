"""R263 offline replay. Lean mode requires the pinned Mathlib environment."""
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
for name,count in reports.items():lean_report(name,name+'263',count)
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
    for name in ('meet','reverse','packets','archive','clocktest','head'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')
if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled263-') as tmp:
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
    from math import atanh
    import numpy as np,json
    from reverse import free
    grid=json.loads(read('index.html').split('const table=')[1].splitlines()[0])
    xi=np.array([2,1j,-1,1-1j])/np.sqrt(8)
    data=[float(free(.6,.8,xi,d,96000)[0]) for d in range(1,25)]
    assert np.max(abs(np.array(data)-grid['free']))<2e-6
    assert grid['finite']==[list(map(float,line.split()[2:])) for line in read('packets.txt').splitlines()[2:]]
    expected=[]
    for a in (-80,-75,-18,0,1,5,19,49,79,80):
        for b in (-80,-41,0,4,18,78,80):
            u,v=a/100,b/100
            s=atanh(u)-atanh(v)
            expected.append([a,b,u-v,s,100*max(0,1-np.exp(-2*s))])
    data=grid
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
                for(const [a,b,gap,s,k] of expected){
                    set('left',a);set('right',b);close('gap',gap);close('delta',s)
                    close('prob',k,.00051);if(gap>0)close('tau',2/gap,.00051)
                    else ok(e('tau').textContent==='No meeting')
                    set('boost',a);close('beta',a/100)
                    ok(Math.abs(parseFloat(e('after').textContent.split('give ')[1])-k)<.00051)
                    if(b===80)size()
                }
                for(const [i,k] of [200/3,64,200/3,0].entries()){
                    e('ex'+'ABCD'[i]).click();close('prob',k,.00051);size()
                }
                for(let d=1;d<=24;d++){
                    set('deadline',d);close('D',d);close('cap',(d+1)**2/(4*d));close('strip',2/d)
                    close('mass',data.free[d-1]*100,.00051)
                    ok(e('window').querySelectorAll('polygon').length===(d===1?0:2));size()
                }
                for(const [i,n] of [12,24,48].entries()){
                    e('s'+n).click()
                    let rows=e('rows').querySelectorAll('.compare b')
                    ok(rows.length===4)
                    rows.forEach((row,j)=>ok(Math.abs(parseFloat(row.textContent.slice(1))-100*data.finite[j][i])<.00051))
                    size()
                }
                return total
            }""",[data,expected])
            assert not errors,errors
            print(f"Browser {width} px. {checks} layout and numerical checks passed.")
            page.close()
        browser.close()
print("R263 replay complete.")
