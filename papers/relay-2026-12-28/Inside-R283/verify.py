"""R283 offline replay. Lean mode requires the pinned Mathlib environment."""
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
reports={'Record':40}
for name,count in reports.items():lean_report(name,(name+'283' if name=='Record' else name),count)
assert sum(reports.values())==40
print(len(expected.splitlines()),"files matched. 40 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('walk','pure','bridge','cycle','range','channel','dilation','compare','pairs'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')
if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled283-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in ['Record']:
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
    import json
    data=json.loads(read('index.html').split('const example=')[1].splitlines()[0])
    from chart import samples
    import numpy as np
    expected=samples()
    assert expected.keys()==data.keys()
    for k in expected:assert np.allclose(data[k],expected[k],rtol=2.e-10,atol=1.e-28)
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
                function check(){
                    const d=+e('d').value,t=+e('b').value,L=+e('L').value,n=+e('n').value
                    const [fv,rv]=expected.walk[d][t]
                    close('at',d);close('lb',t)
                    close('all',100*fv,.00051);close('reject',100*rv,.00051)
                    const [cost,H,plan,mean]=expected.values[d]
                    close('mean',(d+1)*(d+2));close('plan',plan);close('cap',Math.floor(d/2))
                    close('sum',2*Math.floor((d+2)**2/4)); ok(e('tv').textContent==='1 / '+H)
                    ok(Math.abs(H*cost-1)<1e-12)
                    for(const [id,v] of [['f0',fv],['f1',rv]])ok(Math.abs(+e(id).getAttribute('cy')-(214-188*v))<1e-5)
                    const r=expected.reference.find(a=>a[0]===L&&a[1]===n)
                    close('ln',n);close('pop',100*r[2],.00051);close('pure',100*r[3],.00051)
                    close('var',8*n);close('size',n);close('ladder',n+1);close('rho',-2*n/(2*n+1))
                    const bars=e('bars').querySelectorAll('rect')
                    ok(bars.length===2*L)
                    const h=Math.max(...r.slice(4))
                    for(let j=0;j<bars.length;j++){
                        const m=4+(j%2)*L+Math.floor(j/2)
                        ok(Math.abs(+bars[j].getAttribute('height')-160*r[m]/h)<1e-5)
                    }
                }
                for(const a of expected.reference){set('L',a[0]);set('n',a[1]);check()}
                for(let d=0;d<=10;d++){
                    set('d',d)
                    for(let j=0;j<=320;j+=4){set('b',j);check();if(j%80===0)size()}
                }
                for(const b of document.querySelectorAll('button')){b.click();check();size()}
                return total
            }""",[data,expected])
            assert not errors,errors
            print(f"Browser {width} px. {checks} layout and numerical checks passed.")
            page.close()
        browser.close()
print("R283 replay complete.")
