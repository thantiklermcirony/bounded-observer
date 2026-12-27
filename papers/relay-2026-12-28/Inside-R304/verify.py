"""R304 offline replay. Lean mode requires the pinned Mathlib environment."""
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
reports={'Record':30}
for name,count in reports.items():lean_report(name,(name+'304' if name=='Record' else name),count)
assert sum(reports.values())==30
print(len(expected.splitlines()),"files matched. 30 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('threshold','direct','clockwork','test','absorb','drift','latch','survival','extreme'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')
if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled304-') as tmp:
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
    for k in expected:assert np.allclose(data[k],expected[k],rtol=2.e-13,atol=0.)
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
                const chosen=k=>+document.querySelector('[data-'+k+'][aria-pressed=true]').dataset[k]
                function check(){
                    const k=chosen('n'),t=chosen('t'),j=+e('time').value,a=+e('phase').value
                    const n=[51,137,204][k], y=expected.curves[k][j]
                    const [u,v]=expected.bounds.slice(2*(t-15),2*(t-15)+2).map(q=>q[0]/1e4)
                    const tag=document.querySelector('[data-a="-1"]').getAttribute('aria-pressed')==='true'
                    const p=tag ? .625 : expected.flags[a]
                    close('all',v);close('at',3*t);close('left',u);close('right',v)
                    ok(Math.abs(parseFloat(e('fill').style.width)-2.5*v)<.0001)
                    ok(e('slots').querySelectorAll('i:not(.off)').length===t)
                    ok(e('caption').textContent.startsWith(t===16?'Both':'The occupied'))
                    close('hand',n-3);close('cost',n/51,.000501);close('elapsed',j/80)
                    ok(Math.abs(e('cursor').getAttribute('cx')-(20+2.25*j))<1.e-6)
                    ok(Math.abs(e('cursor').getAttribute('cy')-(166-152*y))<1.e-6)
                    if(k===2)ok(e('miss').textContent.startsWith('8.06'))
                    else close('miss',100*(1-expected.curves[k][40]))
                    if(j!==80 && y>.9999995)ok(e('prob').textContent.startsWith('>'))
                    else if(y>0 && y<.0000005)ok(e('prob').textContent.startsWith('<'))
                    else close('prob',100*y)
                    close('flag',100*p);ok(Math.abs(parseFloat(e('level').style.width)-100*p)<.0001)
                    if(!tag)close('angle',a)
                }
                check();size()
                for(const b of document.querySelectorAll('button')){b.click();check();size()}
                for(const b of document.querySelectorAll('[data-n]')){
                   b.click()
                   for(let j=0;j<=160;j++){set('time',j);check();if(j%16===0)size()}
                }
                for(let j=0;j<=180;j++){set('phase',j);check();if(j%30===0)size()}
                return total
            }""",[data,expected])
            assert not errors,errors
            print(f"Browser {width} px. {checks} layout and numerical checks passed.")
            page.close()
        browser.close()
print("R304 replay complete.")
