"""R240 offline replay. Lean mode requires the pinned Mathlib environment."""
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
for name,count in reports.items():lean_report(name,name+'240',count)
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
    for name in ('cones','matrix','mixed','gravity','test','archive','cost','flux','memory'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled240-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in reports:
            run(['lean','-j4','-DwarningAsError=true','-o',str(Path(tmp)/(name+'.olean')),name+'.lean'],name+'-log.txt')


for link in re.findall(r'href="([^"]+)"',read("index.html")):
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
            checks=page.evaluate("""() => {
                const e=id=>document.getElementById(id), n=id=>parseFloat(e(id).textContent);
                const change=(id,v)=>{e(id).value=v;e(id).dispatchEvent(new Event('input'))}
                let count=0;
                const ok=(b)=>{if(!b)throw Error('check '+count);count++}
                const fits=()=>ok(document.documentElement.scrollWidth<=innerWidth)
                const signature=()=>Array.from(document.querySelectorAll('#matrix span:not(.corner)'),x=>x.textContent).join('');
                for(let j=1;j<=6;j++){
                    change('n',j)
                    for(let late of [false,true]){
                        e(late?'after':'before').click()
                        let bits=late?2*j-1:1
                        ok(n('questions')===(late?j*j:1)&&n('states')===2**bits&&n('bits')===bits)
                        for(let r=0;r<=90;r+=5){
                            change('reserve',r);
                            ok(Math.abs(n('budget')-j*j*(10000+r*r)/(10000-r*r))<.005001)
                        }
                        fits()
                    }
                    const old=signature()
                    e('reverse').click()
                    ok(signature()===old)
                    for(let k=0;k<j;k++)for(let id of ['left','right']){
                        e(id+k).click()
                        const now=signature()
                        ok(now.length===j*j&&Array.from(now).every((ch,z)=>(ch!==old[z])===((id==='left'?Math.floor(z/j):z%j)===k)))
                        e(id+k).click()
                    }
                }
                for(let l=55;l<=100;l++){
                    change('load',l)
                    for(let t of [-80,-30,0,30,50,72,80]){
                        change('bias',t);
                        const q=Math.min(l-1,t)/100,L=l/100
                        const [a,b]=e('interval').textContent.split(' – ').map(Number)
                        ok(Math.abs(a-1+L-Math.sqrt(L*(L-q)))<5.01e-7&&Math.abs(b-Math.sqrt(1-q))<5.01e-7&&a<=b)
                    }
                    ok(!e('fill').getAttribute('d').includes('NaN'))
                }
                e('full').click();ok(e('load').value==='100')
                e('partial').click();ok(e('load').value==='90')
                for(let i=0;i<100;i++){
                    change('strength',i);
                    ok(Math.abs(n('square')-(100-i)/(100+i))<5.01e-7)
                    ok(i>=72?e('alt').textContent==='Unstable':Math.abs(n('alt')-(500-7*i)/(500+7*i))<5.01e-7)
                }
                fits(); return count
            }""")
            assert checks==871 and not errors,(checks,errors)
            page.close()
            print('Browser',width,'px.',checks,'layout and numerical checks passed.')
        browser.close()
print("R240 replay complete.")
