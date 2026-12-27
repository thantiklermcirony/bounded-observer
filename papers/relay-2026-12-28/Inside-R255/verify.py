"""R255 offline replay. Lean mode requires the pinned Mathlib environment."""
import argparse,hashlib,os,re,subprocess as sp,sys
from pathlib import Path
root=Path(__file__).resolve().parent
args=argparse.ArgumentParser()
args.add_argument('--portable',action='store_true')
args.add_argument('--lean',action='store_true')
args.add_argument('--browser')
args.add_argument('--long',action='store_true')
opt=args.parse_args()
if not __debug__ or opt.portable and (opt.lean or opt.browser or opt.long):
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
reports={'Record':21}
for name,count in reports.items():lean_report(name,name+'255',count)
assert sum(reports.values())==21
print(len(expected.splitlines()),"files matched. 21 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('local','spectrum','charges','twist','flux','inverse','multiplet','bethe'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')
if opt.long:
    for name in ('spectrum','twist','flux'):
        run([sys.executable,'-B',name+'.py','--long'],name+'-long.txt')
if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled255-') as tmp:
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
import json
raw=read('index.html').split('const data=')[1].split('const target=')[0]
for row,t,g in zip(json.loads(raw),read('twist-long.txt').splitlines()[2:],read('spectrum-long.txt').splitlines()[2:],strict=True):
    assert row==list(map(float,t.split()[1:5]))+[float(g.split()[2])]
print("Interactive data match spectrum and twist logs.",flush=True)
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
                close('gap',.49491074);close('K',4.88460);close('theta',.39663)
                const error=[1.39142033,.45191168,.22679302,.13657553]
                for(let k=0;k<4;k++){
                    set('sites',k)
                    close('size',6+4*k);close('error',error[k]);size()
                }
                for(let i of ['target','free','drift']){
                    e(i).click()
                    ok(e(i).getAttribute('aria-pressed')==='true')
                    if(i==='free'){close('other0',3/13);close('other2',-5/13);close('dim',1.3)}
                    if(i==='target'){close('other1',4);close('dim',.5)}
                    if(i==='drift')ok(+e('other3').textContent<0)
                    size()
                }
                for(let k=1;k<=9;k++){
                    set('stiff',k)
                    for(let j=32;j<=48;j++){
                        set('angle',j)
                        let B=k*(40-j)/100
                        let x=.5+((k-5)*(k-5)+25*B*B)/(20*k)
                        close('dim',x);close('other2',-k/(2*x));close('other3',5*B/(2*x))
                        for(let a of document.querySelectorAll('#other span'))ok(parseFloat(a.style.width)<51)
                    }
                }
                e('square').click();close('diff',0);close('plus',50)
                e('fourth').click();close('diff',-576);close('minus',1250)
                size()
                return total
            }""")
            assert not errors,errors
            print(f"Browser {width} px. {checks} layout and numerical checks passed.")
            page.close()
        browser.close()
print("R255 replay complete.")
