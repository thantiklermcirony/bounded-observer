"""R161 offline replay. No access to earlier working directories is needed."""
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
lean_report('Reach', 'Reach', 23)
print(len(expected.splitlines()),"files matched. 23 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('read', 'tip', 'short', 'echo', 'finite', 'clock', 'loops', 'mixing', 'frame'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')
if opt.lean:
    for name in ('Reach',):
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


            from math import cos,pi,sqrt
            def pct(key,p):
                assert abs(float(value(key).rstrip('%'))-100*p)<=.000501,(key,value(key),p)
            assert page.locator('#web circle').count()==17
            arr=page.evaluate("() => Array.from({length:101},(_,i)=>distribution(4,i/100))")
            for i,dist in enumerate(arr):
                p=(1-cos(pi*i/100))**2/36
                assert abs(sum(dist)-1)<1e-13 and min(dist)>=0 and abs(dist[16]-p)<1e-14
            for k in range(5):
                page.click('#s'+str(k))
                assert page.get_attribute('#s'+str(k),'aria-pressed')=='true'
                assert page.locator('#web circle').count()==17
                ok()
            for i in range(0,101,4):
                page.locator('#pulse').fill(str(i))
                p=(1-cos(pi*i/100))**2/36
                pct('weight',p)
                for key in ('lo','hi'):pct(key,(1-p)/2)
                assert abs(float(value('gap'))-p*(1-p)**3)<.000000501
                ok()
            for i in range(0,501,10):
                page.locator('#t').fill(str(i))
                a=pi*i/100
                pct('pure',cos(a)**2)
                pct('other',(7*cos(a)/8+(1+2*cos(sqrt(1.5)*a))/24)**2)
                ok()
            for k,i in [('off',0),('peak',100),('start',0),('rule',500)]:
                page.click('#'+k)
                assert int(page.input_value('#pulse' if k in ('off','peak') else '#t'))==i
                ok()
            for i in range(21):
                page.locator('#fails').fill(str(i))
                assert value('decision')==('Choose attachment.' if i>=4 else 'Choose reference.')
                ok()
            page.close()
        browser.close()
        print('Four widths. Five steps, 101 distributions, 26 pulse and 51 time readings, four presets and all trial decisions per width. PASS')
print('PASS')
