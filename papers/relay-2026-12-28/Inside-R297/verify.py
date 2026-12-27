"""R297 offline replay. Lean mode requires the pinned Mathlib environment."""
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
for name,count in reports.items():lean_report(name,(name+'297' if name=='Record' else name),count)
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
    for name in ('split','balance','together','order'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')
if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled297-') as tmp:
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
    for k in expected:assert np.allclose(data[k],expected[k],rtol=2.e-13,atol=1.e-30)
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
                    const m=+e('mix').value,j=+e('steps').value
                    const [a,b,c]=expected.rows[m][j-1],p=expected.pairs[m]
                    close('at',2*j);close('dir',a,5.1e-10);close('prod',b,5.1e-10)
                    close('all',c,c*6.e-6)
                    close('fresh',p[1]*100,.000501);close('held',p[2]*100,.000501);close('pair',p[3]*100,.0000051)
                    ok(document.querySelectorAll('[data-step][aria-pressed=true]').length===1)
                    for(const btn of document.querySelectorAll('[data-step]')){
                        const k=+btn.dataset.step
                        ok(btn.classList.contains('diff')===(expected.rows[m][k-1][2]>0))
                        ok((btn.getAttribute('aria-pressed')==='true')===(k===j))
                    }
                }
                check()
                for(let m=0;m<=9;m++){
                    set('mix',m)
                    for(let j=1;j<=20;j++){set('steps',j);check();if(j%5===0)size()}
                    for(const b of document.querySelectorAll('button')){b.click();check()}
                }
                return total
            }""",[data,expected])
            assert not errors,errors
            print(f"Browser {width} px. {checks} layout and numerical checks passed.")
            page.close()
        browser.close()
print("R297 replay complete.")
