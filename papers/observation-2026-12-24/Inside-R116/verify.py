"""R116 offline replay. No access to earlier working directories is needed."""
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
lean_report('Bridge','BO116',17)
lean_report('Physical/Time','BO116.Time',5)
print(len(expected.splitlines()),'files matched. 22 saved dependency reports. Local Markdown links checked.',flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('Physical/check','Physical/precision','Six/check','Material/check','Material/polynomial'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')
if opt.lean:
    for name in ('Bridge','Physical/Time'):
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
            assert value('tries')=='542' and value('purity')=='0.51966136'
            initial=value('va')
            page.click('#both')
            assert value('va')==initial==value('vb') and value('tries')=='No change'
            page.click('#split')
            page.click('#along')
            assert value('tries')=='No change' and value('va')=='1.0000000'
            page.click('#across')
            for eta,count in [(0,'No change'),(1,'88,581'),(6,'2,330'),(12,'542')]:
                page.locator('#eta').fill(str(eta))
                assert value('tries')==count
                ok()
            page.locator('#angle').fill('1')
            page.locator('#eta').fill('.1')
            ok()
            page.click('#reset')
            for ctl in page.locator('summary').all():ctl.click()
            ok()
            if w==1200:
                assert page.evaluate("""() => {
                   for(let i=0;i<=120;i++)for(let j=0;j<=90;j+=3){
                     const e=i/10,t=stats(e,j,false),u=stats(e,j,true);
                     const v=Math.sqrt((48-e+e*Math.cos(Math.PI*j/180)**2)/48);
                     const q=(1+Math.exp(-6*(1-v)))/(1+Math.exp(-3*(1-v)))**2;
                     const f=(1-Math.cos(Math.PI*(1-v)/2))/4;
                     if(!(Math.abs(v-t.x)<1e-12 && t.x===u.x && u.x===u.y && u.p===0 &&
                       Math.abs(t.p-f)<1e-13 && Math.abs(t.q-q)<1e-12))return false;
                   }
                   return true;
                }""")
            page.close()
        browser.close()
        print('Four widths, both laws, slider endpoints, 3751 numerical comparisons and links passed.')
print('PASS')
