"""R117 offline replay. No access to earlier working directories is needed."""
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
lean_report('Bridge','BO117',28)
lean_report('Repair/Repair','Repair',2)
print(len(expected.splitlines()),'files matched. 30 saved dependency reports. Local Markdown links checked.',flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('Clock/check','Clock/batch','Menu/check','Menu/energy','Menu/optimize','Geometry/check','Repair/check','Relative/check','Mixed/check','Reuse/check'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')
if opt.lean:
    for name in ('Bridge','Repair/Repair'):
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
            assert value('tries')=='6,499' and value('p1')=='46.429%' and value('p2')=='53.571%'
            assert value('floor')=='0.109%' and value('herald')=='7.031%'
            page.click('#ba')
            assert value('order').startswith('2')
            page.click('#gate')
            assert value('p1')==value('p2')=='50.000%'
            page.click('#gate')
            for c in ['0','.94','.5']:
                page.locator('#t').fill(c)
                ok()
            page.click('#ab')
            for m in [1,8,3]:
                page.locator('#m').fill(str(m))
                page.locator('#l').fill(str(m))
                assert value('err')=='0.000%' and value('tries')=='No finite guarantee.'
                page.locator('#u').fill('0')
                assert value('floor')=='0.277%'
                page.locator('#u').fill(str((2**m-1)/2))
                assert value('floor')=='0.000%'
                ok()
            page.click('#reset')
            assert value('tries')=='6,499' and value('floor')=='0.109%'
            page.click('summary')
            ok()
            if w==1200:
                assert page.evaluate("""()=>{
                  for(let i=0;i<=94;i++){
                    $('t').value=i/100;loop()
                    let a=i/100, q=(a/(1+Math.sqrt(1-a*a)))**2
                    let p=.5-q/(2*(1+q*q))
                    if(Math.abs(parseFloat($('p1').textContent)/100-p)>5.1e-6)return false
                  }
                  for(let n=1;n<=8;n++)for(let i=0;i<=20;i++){
                    let u=i*(2**n-1)/40,tt=alloc(n,u)
                    if(tt.some(t=>t<0||t>.5))return false
                    if(Math.abs(tt.reduce((a,v,j)=>a+v*2**j,0)-u)>1e-8)return false
                    let l=der(1-2*tt[0])
                    if(tt.some((t,j)=>Math.abs(der(1-2*t)-Math.min(l*2**j,der(1)))>1e-9))return false
                  }
                  const T=alloc(3,1)
                  return Math.abs(T.reduce((a,b)=>a+G(1-2*b),0)/3-.001094467)<1e-9
                }""")
            page.close()
        browser.close()
        print('Four widths, both orders, gate, links, 95 contrasts and 168 energy allocations passed.')
print('PASS')
