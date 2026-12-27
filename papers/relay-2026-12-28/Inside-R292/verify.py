"""R292 offline replay. Lean mode requires the pinned Mathlib environment."""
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
reports={'Record':45}
for name,count in reports.items():lean_report(name,(name+'292' if name=='Record' else name),count)
assert sum(reports.values())==45
print(len(expected.splitlines()),"files matched. 45 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('recover','gentle','menu','audit','order','compare','flow','tails','optimal'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')
if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled292-') as tmp:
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
                    const n=+e('levels').value, r=+e('rank').value, h=+e('depth').value
                    const a=expected.sharp.find(v=>v[0]===n&&v[1]===r&&v[2]===h)
                    ok(+e('rank').max===Math.floor(n/2))
                    close('at',n);close('r',r);close('h',h)
                    ok(e('tiles').children.length===n);ok(e('tiles').querySelectorAll('.hit').length===r)
                    close('all',100*a[3],.000501);close('acc',100*a[4],.000501)
                    ok(e('note').textContent.startsWith(a[3]===0?'The groups':'The average'))
                    const i=+e('cuts').value,both=e('double').getAttribute('aria-pressed')==='true'
                    ok(e('single').getAttribute('aria-pressed')===String(!both))
                    close('count',i);close('gap',both?0:100*expected.weak[i-1][2],.000501)
                    ok(e('reason').textContent.startsWith(both?'Overlaps':(i>=7?'Always':'The records')))
                    const [j,y,d]=expected.rows[+e('path').value]
                    close('classical',j);close('ceiling',100*y);close('extra',100*d)
                    for(const [id,z] of [['dot',y],['dot2',j/100]]){
                        ok(Math.abs(+e(id).getAttribute('cx')-50-3.8*j)<1e-7)
                        ok(Math.abs(+e(id).getAttribute('cy')-(230-212*z))<1e-7)
                    }
                }
                check()
                for(const [m,r,h] of expected.sharp){
                    set('levels',m);set('rank',r);set('depth',h);check()
                    if(h===9||h===1)size()
                }
                for(let j=0;j<=100;j++){set('path',j);check();if(j%20===0)size()}
                for(const id of ['double','single']){
                    e(id).click()
                    for(let i=1;i<=10;i++){set('cuts',i);check();size()}
                }
                for(const b of document.querySelectorAll('button')){b.click();check();size()}
                return total
            }""",[data,expected])
            assert not errors,errors
            print(f"Browser {width} px. {checks} layout and numerical checks passed.")
            page.close()
        browser.close()
print("R292 replay complete.")
