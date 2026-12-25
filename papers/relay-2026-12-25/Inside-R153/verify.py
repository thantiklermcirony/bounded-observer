"""R153 offline replay. No access to earlier working directories is needed."""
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
lean_report('Pulse', 'Pulse', 7)
print(len(expected.splitlines()),"files matched. 7 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('service', 'source', 'precision'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')
if opt.lean:
    for name in ('Pulse',):
        run(['lean','-j4','-DwarningAsError=true',name+'.lean'],name+'-log.txt')
if opt.browser:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pl:
        browser=pl.chromium.launch(executable_path=opt.browser,headless=True)
        for w in (320,390,768,1200):
            page=browser.new_page(viewport={'width':w,'height':970},device_scale_factor=.75)
            errs=[]
            page.on('pageerror',lambda e:errs.append(str(e)))
            page.goto((root/'index.html').as_uri())
            def value(name):return page.locator('#'+name).text_content()
            def ok():
                assert not errs,errs
                assert page.evaluate('document.documentElement.scrollWidth')<=w
            ok()
            def links(here):
                for f in page.locator('a').evaluate_all("links=>links.map(x=>x.getAttribute('href'))"):
                    dest=(here/f).resolve()
                    assert dest.is_file() and dest.is_relative_to(root)
            links(root)


            samples=page.evaluate('''()=>{
              const by=s=>document.getElementById(s),val=s=>parseFloat(by(s).textContent);
              function set(s,i){by(s).value=i;by(s).dispatchEvent(new Event(s==='kind'?'change':'input'))}
              let data=[];
              for(let m of ['m','q','s']){
                set('kind',m);
                for(let i=10;i<=95;i++){set('f',i);data.push([m,i,val('y'),val('z'),val('diff')])}
              }
              for(let j=1;j<=16;j++){
                set('d',j);for(let i=0;i<=16;i++){set('tol',i);data.push([j,i,val('best'),val('mse')])}
              }
              return data
            }''')
            assert len(samples)==530
            for m,i,y,z,d in samples[:258]:
                H=10/21 if m=='q' else 1
                def f(x):
                    if m=='q':return x-x*x/2
                    return x/(1+x)+(x*(x-1)*(x-.75)*(x-1/7)/100 if m=='s' else 0)
                assert abs(f(H*i/100)/f(H)-y/100)<5.01e-9
                assert abs(f(H*(1-z/100))/f(H)-(1-i/100))<1.1e-8
                assert abs(d-y+z)<1.1e-6
            for j,i,win,mse in samples[258:]:
                assert win==min(100,200*j*i/64)
                assert abs(mse-1/(12*j*j))<5.01e-8
            page.locator('#half').click()
            assert value('percent')=='50%' and float(value('diff'))!=0
            page.locator('#three').click()
            assert value('percent')=='75%' and float(value('diff'))==0
            ok()
            page.close()
        browser.close()
        print('Four widths, 258 reflections, 272 aiming settings and two presets per width. PASS')
print('PASS')
