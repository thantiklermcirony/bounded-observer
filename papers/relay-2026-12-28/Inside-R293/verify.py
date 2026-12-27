"""R293 offline replay. Lean mode requires the pinned Mathlib environment."""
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
reports={'Record':47}
for name,count in reports.items():lean_report(name,(name+'293' if name=='Record' else name),count)
assert sum(reports.values())==47
print(len(expected.splitlines()),"files matched. 47 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('rank','multi','witness','infer','hard','control','tape','room','tag','echo','robust'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')
if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled293-') as tmp:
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
                    const [j,d,p,w]=expected.angle[+e('angle').value]
                    const phase=e('phase').getAttribute('aria-pressed')==='true'
                    ok(e('real').getAttribute('aria-pressed')===String(!phase))
                    close('at',j);close('dist',phase?0:d*100,.00051)
                    close('all',p*100,.00051);close('width',w,.0000051);close('extra',(w/3-1)*100,.00051)
                    ok(Math.abs(+e('dot').getAttribute('cx')-25-300*j/180)<1e-8)
                    ok(Math.abs(+e('dot').getAttribute('cy')-149+132*p)<1e-8)
                    ok(e('signal').textContent.startsWith(j===0?'The room':j===180?'The sign':phase?'A phase':j===90?'The marker keeps':'The marker carries'))
                    const [pct,t,g]=expected.cost[+e('eps').value]
                    close('tol',pct);close('norm',t*100,.00051);close('cost',g,.0000051)
                    ok(Math.abs(parseFloat(e('fill').style.width)-100*t)<.001)
                    const [k,a,b,c,f]=expected.labels[+e('length').value-1]
                    close('len',k)
                    for(const [id,z] of [['avg',a],['latest',b],['adaptive',c],['fixed',f]])
                         ok(+e(id).textContent.replaceAll(',','')===z)
                    ok(e('which').textContent.startsWith(k<=2?'All four':'The full'))
                    const m=+e('levels').value,r=+e('rank').value
                    const [,,s,h]=expected.rates.find(z=>z[0]===m&&z[1]===r)
                    close('m',m);close('k',r)
                    ok(+e('rank').max===m)
                    ok(e('tiles').children.length===m&&e('tiles').querySelectorAll('.hit').length===r)
                    for(const [id,z] of [['pre',s],['adapt',h]])
                         ok(e(id).textContent===(z?2**z+'×':'No rate'))
                }
                check()
                for(const id of ['real','phase']){
                    e(id).click()
                    for(let i=0;i<=180;i++){set('angle',i);check();if(i%30===0)size()}
                }
                for(const [m,k] of expected.rates){set('levels',m);set('rank',k);check();size()}
                for(const [j] of expected.labels){set('length',j);check();size()}
                for(const [j] of expected.cost){set('eps',j);check();if(j%5===0)size()}
                for(const b of document.querySelectorAll('button')){b.click();check();size()}
                return total
            }""",[data,expected])
            assert not errors,errors
            print(f"Browser {width} px. {checks} layout and numerical checks passed.")
            page.close()
        browser.close()
print("R293 replay complete.")
