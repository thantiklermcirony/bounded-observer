"""R305 offline replay. Lean mode requires the pinned Mathlib environment."""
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
for name,count in reports.items():lean_report(name,(name+'305' if name=='Record' else name),count)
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
    for name in ('frame','notes','ring','singular','delay','effect','game','threshold'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')
if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled305-') as tmp:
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
                    const k=chosen('n'),t=+e('time').value,i=chosen('mode'),q=+e('count').value,j=+e('leak').value
                    const n=expected.sizes[k],g=expected.game[i],r=expected.scan[t-1]
                    close('all',100*g[0]);close('bound',100*g[1]);close('at',t);close('rate',j)
                    ok(Math.abs(parseFloat(e('fill').style.width)-100*g[0])<.0001)
                    ok(e('verdict').textContent.startsWith(j<=64?'Some':'Always'))
                    const bars=Array.from(e('bars').querySelectorAll('i'))
                    ok(bars.length===8)
                    bars.forEach((b,l)=>ok(Math.abs(parseFloat(b.style.height)-100*expected.odds[i][l])<.0001))
                    if(t<=2)close('guess',100*expected.label[t-1])
                    else ok(e('guess').textContent==='Not computed')
                    close('full',100*r[5]);close('worst',100*r[4]);close('lo',100*r[2]);close('hi',100*r[3])
                    ok(Math.abs(e('cursor').getAttribute('cx')-(18+21.6*(t-1)))<1.e-6)
                    ok(Math.abs(e('cursor').getAttribute('cy')-(156-280*(r[4]-.5)))<1.e-6)
                    const [p,u,v]=expected.counts[k][q]
                    close('m',q);close('kept',n-q);close('info',u);close('more',u-v)
                    ok(+e('count').max===n)
                    if(p<.0000005)ok(e('right').textContent.startsWith('<'))
                    else close('right',100*p)
                    if(q&&v<.00005)ok(e('pref').textContent.startsWith('<'))
                    else close('pref',v)
                    ok(Math.abs(parseFloat(e('bar').style.width)-100*u/n)<.0001)
                }
                check();size()
                for(const b of document.querySelectorAll('button')){b.click();check();size()}
                for(const b of document.querySelectorAll('[data-n]')){
                   b.click()
                   for(let j=0;j<=+e('count').max;j++){set('count',j);check();if(j%10===0)size()}
                }
                for(let j=0;j<=100;j++){set('leak',j);check();if(j%10===0)size()}
                for(let j=1;j<=16;j++){set('time',j);check();size()}
                return total
            }""",[data,expected])
            assert not errors,errors
            print(f"Browser {width} px. {checks} layout and numerical checks passed.")
            page.close()
        browser.close()
print("R305 replay complete.")
