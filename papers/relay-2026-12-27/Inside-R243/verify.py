"""R243 offline replay. Lean mode requires the pinned Mathlib environment."""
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
reports={'Record':26}
for name,count in reports.items():lean_report(name,name+'243',count)
assert sum(reports.values())==26
print(len(expected.splitlines()),"files matched. 26 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('dual','exchange','packets','tilt','pulse','observer','journeys','finite'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled243-') as tmp:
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
from fractions import Fraction
for name in ('example','control'):
    import csv
    rows=list(csv.reader(read(name+'.csv').splitlines()))
    assert rows[0]==['n','aligned_lower','visibility_lower'] and len(rows)==242
    assert [int(line[0]) for line in rows[1:]]==list(range(241))
    assert Fraction(rows[1][-1])==Fraction(9,10)
print("Both finite test tables matched.")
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
                for(const [id,dim,cost] of [['two',8,2.9664713],['four',10,3.2883994],['one',7,2.7738263]]){
                    e(id).click()
                    close('dim',dim);close('cost',cost)
                    e('extra').click()
                    ok(e('spanmsg').classList.contains('bad'))
                    e('edge').click()
                    ok(!e('spanmsg').classList.contains('bad'))
                    e('home').click()
                    close('jumpv',0);size()
                }
                for(let i=10;i<=99;i++){
                    set('visibility',i)
                    let minimal=1
                    while(Math.cos(Math.PI/(minimal+1))+1e-11<i/100)minimal++
                    close('sites',minimal)
                    close('dim',minimal+1)
                    ok(parseFloat(e('cost').textContent)>0)
                    ok(e('trackgrid').childElementCount===minimal+1)
                }
                set('visibility',90)
                for(let i=1;i<=8;i++){
                    set('left',i)
                    for(let j=0;j<=8;j++){
                        set('right',j)
                        close('dim',6+i+j)
                        close('cost',2.77382627+Math.log2((6+i+j)/7))
                        for(let k=-i-1;k<=j+1;k++){
                            set('jump',k)
                            ok(e('spanmsg').classList.contains('bad')===(k < -i || k>j))
                        }
                    }
                }
                set('visibility',99)
                size()
                e('cal').click();close('loss',0)
                e('peak').click();close('loss',2/38)
                for(let i=0;i<=400;i++){
                    set('theta',i)
                    close('loss',(1-Math.cos(i*Math.PI/100))/38,.0000051)
                }
                for(let i=0;i<=180;i++){
                    set('err',i)
                    ok(e('sep').classList.contains('bad')===(i>=131))
                    close('errv',i/10000)
                }
                size()
                return total
            }""")
            assert not errors,errors
            print(f"Browser {width} px. {checks} layout and numerical checks passed.")
            page.close()
        browser.close()
print("R243 replay complete.")
