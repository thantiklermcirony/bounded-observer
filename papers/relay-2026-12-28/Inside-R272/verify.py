"""R272 offline replay. Lean mode requires the pinned Mathlib environment."""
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
reports={'Record':16}
for name,count in reports.items():lean_report(name,(name+'272' if name=='Record' else name),count)
assert sum(reports.values())==16
print(len(expected.splitlines()),"files matched. 16 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('filter','pulses','chain','counts','fit','cert'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')
if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled272-') as tmp:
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
    from fit import design
    C,B,f=design(1.62,24,.61)
    expected=[[round(float(x),7) for x in a] for a in [*C,C.mean(axis=0),f]]
    trials=[list(map(int,line.split()[4:])) for line in read('fit.txt').splitlines() if line.startswith(('1.50 ','1.62 '))]
    fresh=[list(map(int,line.split()[-3:])) for line in read('fit.txt').splitlines() if line.startswith('Fresh paths')]
    assert data[1:]==[trials,fresh] and len(fresh)==4 and len(trials)==20
    assert all(abs(x-y)<2e-7 for t,u in zip(data[0],expected) for x,y in zip(t,u))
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
                const [a,trials,fresh]=data
                ok(e('chain').querySelectorAll('circle').length===18)
                function full(id){return Number(e(id).textContent.replaceAll(',',''))}
                for(let i=0;i<3;i++){
                    e('choices').children[i].click()
                    const p=e('chart').querySelectorAll('polyline')
                    ok(p.length===2)
                    for(const line of [0,1]){
                        const v=line?a[i]:a[3]
                        ok(p[line].points.length===v.length)
                        v.forEach((u,k)=>ok(Math.abs(p[line].points[k].y-(106-93*u))<.001))
                    }
                    size()
                }
                for(let i=0;i<5;i++){
                    e('configs').children[i].click()
                    for(let j=0;j<4;j++){
                        set('power',j+3)
                        const [fit,n,good]=trials[4*i+j]
                        ok(full('budget')===4*([40,80,80,80,120][i]-1)*10**(3+j))
                        ok(full('count')===10**(3+j))
                        close('returned',fit);close('right',n);close('hits',good);close('pct',good)
                        ok(parseFloat(e('miss').style.width)===fit-good)
                        ok(parseFloat(e('reject').style.width)===100-fit)
                        ok(parseFloat(e('win').style.width)===good)
                        size()
                    }
                }
                for(let i=0;i<2;i++){
                    set('window',i)
                    close('small',fresh[i*2][2]);close('wide',fresh[i*2+1][2])
                    close('total',fresh[i*2][2]+fresh[i*2+1][2]);size()
                }
                return total
            }""",[data,expected])
            assert not errors,errors
            print(f"Browser {width} px. {checks} layout and numerical checks passed.")
            page.close()
        browser.close()
print("R272 replay complete.")
