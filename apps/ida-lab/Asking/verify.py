"""IDA-Asking offline replay. No access to earlier working directories is needed."""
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
lean_report('Asking', 'Asking', 7)
print(len(expected.splitlines()),"files matched. 7 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('check',):
        run([sys.executable,'-B',name+'.py'],name+'.txt')
if opt.lean:
    for name in ('Asking',):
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
                    if f.startswith('#'):
                        assert page.locator(f).count()==1
                        continue
                    dest=(here/f).resolve()
                    assert dest.is_file() and dest.is_relative_to(root)
            links(root)


            for i,(l,h) in enumerate([(40,60),(45,55),(20,60),(35,55)]):
                page.locator('#ex'+str(i)).click()
                assert value('lo')==str(l)+'%' and value('hi')==str(h)+'%',value('range')
                ok()
            rows=page.evaluate('''()=>{
             const $=s=>document.getElementById(s),read=s=>parseFloat($(s).textContent);
             function set(s,v){$(s).value=v;$(s).dispatchEvent(new Event('input'))}
             const rows=[];
             for(let i of [0,1,2,3]){
               $('ex'+i).click();
               for(let k=0;k<=100;k++){
                 set('k',k);
                 rows.push([...'ysark'].map(s=>Number($(s).value)).concat([$('result').hidden,read('lo'),read('hi'),read('minLo'),read('minHi')]))
               }
             }
             return rows;
            }''')
            for y,s,a,r,k,hidden,lo,hi,cl,ch in rows:
                cost=lambda x: abs(x-a)+abs(r-s-x+a)
                allowed=[i/2 for i in range(201) if i/2<=y and 0<=r-i/2<=100-y and cost(i/2)<=k]
                assert hidden==bool(not allowed)
                if allowed:
                    assert (lo,hi)==(min(allowed),max(allowed))
                    assert (cl,ch)==(cost(lo),cost(hi))
            page.locator('#ex0').click()
            page.locator('#a').fill('99')
            assert page.locator('#result').is_hidden()
            ok()
            page.close()
        browser.close()
        print('Four widths. 4 presets and 404 cap values per width, plus invalid joint. PASS')
print('PASS')
