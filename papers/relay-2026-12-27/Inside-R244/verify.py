"""R244 offline replay. Lean mode requires the pinned Mathlib environment."""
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
reports={'Record':25}
for name,count in reports.items():lean_report(name,name+'244',count)
assert sum(reports.values())==25
print(len(expected.splitlines()),"files matched. 25 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if not r.returncode and out=='echo.txt':
        import json
        line=r.stdout.strip().splitlines()[-1]
        pts=json.loads(line)
        assert len(pts)==6 and all(len(z)==2 and all(len(k)==141 for k in z) for z in pts)
        assert 'const traces='+line+';' in read('index.html')
        r.stdout=r.stdout.strip().rsplit('\n',1)[0]
        print("All 1,692 embedded samples regenerated.",flush=True)
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('echo','common','gravity','variation','pressure','dynamics','short'):
        run([sys.executable,'-B',name+'.py']+(['--chart'] if name=='echo' else []),name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled244-') as tmp:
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
                for(let j=0;j<3;j++){
                    document.querySelectorAll('#scale button')[j].click()
                    for(let i=0;i<=140;i++){
                        set('tick',i)
                        close('time',i*.00256,.0000051)
                        for(let m=0;m<2;m++) {
                            close('q'+m,traces[2*j+m][0][i],.0000051)
                            close('r'+m,traces[2*j+m][1][i],.0000051)
                        }
                    }
                    document.querySelector('#loc [data-v="125"]').click()
                    close('q0',0);close('q1',0)
                    close('r0',[.39756,1.59033,6.36276][j])
                    close('r1',[.56288,2.25119,8.99929][j])
                    ok(e('remark').textContent.includes('returned'));size()
                    document.querySelector('#loc [data-v="0"]').click()
                    close('r0',0);close('r1',0)
                    for(const c of ['pulse','rods'])ok(e(c).width>160)
                }
                for(let j=1;j<=5;j++){
                    set('laws',j)
                    for(let i=25;i<=100;i++){
                        set('width',i)
                        close('factor', costs[j-1]/costs[0]*10000/i/i,.0051)
                        if(i===25)size()
                    }
                }
                for(let j=0;j<3;j++){
                    document.querySelectorAll('#mode button')[j].click()
                    ok(document.querySelectorAll('#powers .on').length===[4,7,6][j])
                    ok(e('why').classList.contains('bad')===(j===2))
                    ok(e('count').textContent===['72,000,000','42,642','Any'][j])
                    size()
                }
                return total
            }""")
            assert not errors,errors
            print(f"Browser {width} px. {checks} layout and numerical checks passed.")
            page.close()
        browser.close()
print("R244 replay complete.")
