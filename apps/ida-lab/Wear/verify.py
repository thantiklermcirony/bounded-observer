"""IDA-Wear offline replay. No access to earlier working directories is needed."""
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
lean_report('Wear', 'Wear', 8)
print(len(expected.splitlines()),"files matched. 8 saved dependency reports. Local Markdown links checked.",flush=True)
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
    for name in ('Wear',):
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
                    if f.startswith('#'):continue
                    dest=(here/f).resolve()
                    assert dest.is_file() and dest.is_relative_to(root)
            links(root)


            import math
            def compare(k,target):
                page.locator('#k').fill(str(k))
                page.locator('#t').fill(str(target))
                vals=[int(page.locator('#'+f).input_value()) for f in ('c0','c1','c2','w0','w1','w2','w3','w4')]
                g,h,_,a,b,c,d,u=vals
                n,m=sum(vals[:3]),sum(vals[3:])
                eps=math.sqrt(.5*(1/n+1/m)*math.log(20))
                upper=min(1,1-b/m-g/n+k/100+eps)
                assert abs(float(value('ceiling'))-100*upper)<.005001
                assert value('status').startswith('Target excluded')==(upper+1e-12<target/100)
                low,high=map(float,value('range').split(' to '))
                assert abs(low-100*(max(0,a/m-k/100)+h/n-1))<.005001
                assert abs(high-100*(min(1,1-b/m+k/100)-g/n))<.005001
                assert page.locator('#result').is_visible()
                ok()
            for i in range(4):
                page.locator('#ex'+str(i)).click()
                for k,t in [(0,5),(3,5),(5,20),(100,1),(15,0)]:compare(k,t)
            for key,s in [('w0','-1'),('w0','1.5'),('w0','10000001'),('w0','')]:
                page.locator('#'+key).fill(s)
                assert page.locator('#result').is_hidden() and value('warning')
            page.locator('#ex1').click()
            for f in ['c0','c1','c2']:page.locator('#'+f).fill('0')
            assert page.locator('#result').is_hidden()
            page.locator('#c2').fill('250')
            compare(0,5)
            page.close()
        browser.close()
        print('Four widths, 21 comparisons and five invalid inputs per width. PASS')
print('PASS')
