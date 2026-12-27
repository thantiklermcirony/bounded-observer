"""R242 offline replay. Lean mode requires the pinned Mathlib environment."""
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
reports={'Record':35}
for name,count in reports.items():lean_report(name,name+'242',count)
assert sum(reports.values())==35
print(len(expected.splitlines()),"files matched. 35 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('spectrum','channels','selection','bridge','tilt','production','rods','clock','windows','mixture','returns'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled242-') as tmp:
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
import csv,json
samples=list(csv.reader(read('trial.csv').splitlines()))[1:]
expected_rows=[[[float(v) for v in r[1:]] for r in samples if r[0]==name] for name in ('I','J','K')]
assert [len(rows) for rows in expected_rows]==[90,90,90]
assert json.loads(read("index.html").split("const data=")[1].splitlines()[0])==expected_rows
print("270 embedded clock observations matched.")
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
                const el=id=>document.getElementById(id)
                let n=0
                function ok(condition){if(!condition)throw Error("Assertion "+n);n++}
                function close(id,value,eps=.000051){ok(Math.abs(Number(el(id).textContent)-value)<=eps)}
                function set(id,i){el(id).value=i;el(id).dispatchEvent(new Event('input'))}
                function size(){
                   ok(document.documentElement.scrollWidth<=innerWidth)
                   for(const e of document.querySelectorAll('button,.data div,nav,label,h1,h2,section,.number')){
                       ok(e.scrollWidth<=e.clientWidth+1)
                   }
                }
                size()
                ok(el('pred').textContent==='1.12605 – 1.13058')
                ok(el('fit').textContent==='0.49454 – 0.50536')
                const fixed=el('blank').textContent
                for(const b of document.querySelectorAll('[data-change]')){
                    b.click()
                    ok(el('change').value===b.dataset.change)
                    ok(el('verdict').classList.contains('fail')===(b.dataset.change!=='0'))
                    size()
                }
                for(let i=-300;i<=300;i++){
                    set('change',i)
                    const r=el('actual').textContent.split(' – ').map(Number)
                    const m=(1+i/10000)*1.12829075
                    ok(r[0]<m&&r[1]>m&&r[1]-r[0]<.00027)
                    ok(el('pred').textContent==='1.12605 – 1.13058'&&el('blank').textContent===fixed)
                    if(Math.abs(i)>4)ok(el('verdict').classList.contains('fail'))
                }
                function test(percentage,step){
                   const area=Math.pow(2,step/100)
                   const v=1/(1+(100/percentage-1)/area)
                   const p=v*(1-v)
                   close('beta',v,.0000051);close('geom',p,.0000051)
                   close('coef',p,.00000051);close('A',area,.000501)
                   const c=Math.pow(.01*p/(24*Math.PI),2)
                   ok(Math.abs(Number(el('yield').textContent)/c-1)<.00051)
                }
                for(let j=10;j<=90;j++){
                    set('mix',j)
                    el('max').click()
                    test(j,Number(el('area').value))
                    ok(Number(el('coef').textContent)>.24999)
                    el('reset').click()
                    ok(el('area').value==='0')
                }
                set('mix',30)
                for(let i=-400;i<=400;i++){set('area',i);test(30,i)}
                for(let i=0;i<=240;i++){
                    set('tilt',i)
                    const x=i*i/20000
                    close('need',x*Math.sqrt(1+x))
                    ok(el('tiltmsg').classList.contains('fail')===(x*x*(1+x)>=1))
                }
                el('hide').click()
                close('d1',0);close('d2',25/256)
                el('show').click()
                close('d1',.125*(1-.875/2))
                el('agree').click()
                ok(!el('diagnosis').classList.contains('fail'))
                for(let i=1;i<=20;i++){
                    set('probe',i)
                    for(let j=14;j<=56;j++){
                        set('expansion',j)
                        const v=i/40
                        const res=z=>.5-.25*z-v*v*(1-z)-v*(1-v)
                        close('d1',res(j/28),.00000051);close('d2',res(.25),.00000051)
                        ok(el('diagnosis').classList.contains('fail')===(i<20))
                    }
                }
                size()
                return n
            }""")
            assert not errors,errors
            print(f"Browser {width} px. {checks} layout and numerical checks passed.")
            page.close()
        browser.close()
print("R242 replay complete.")
