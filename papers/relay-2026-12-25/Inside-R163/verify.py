"""R163 offline replay. No access to earlier working directories is needed."""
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
lean_report('FourPaths', 'FourPaths', 14)
lean_report('Plane', 'Plane', 8)
print(len(expected.splitlines()),"files matched. 22 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('witness', 'plane', 'triple', 'shorter', 'display'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')
if opt.lean:
    for name in ('FourPaths', 'Plane'):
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


            from math import cos,sin,cosh,sinh,acosh,pi
            import display
            def pct(key,p):
                assert abs(float(value(key).rstrip('%'))-100*p)<=.005001,(key,value(key),p)
            def approx(key,p):
                assert abs(float(value(key))-p)<=.0000501,(key,value(key),p)
            def setval(key,j):
                page.locator('#'+key).fill(str(j))
            if w==320:ref=[display.paths(j/100) for j in range(151)]
            arr=page.evaluate("() => Array.from({length:151},(_,i)=>paths(i/100))")
            for q,goal in zip(arr,ref,strict=True):
                for a,b in zip(q,goal,strict=True):
                    assert len(a)==len(b)==4 and max(abs(x-y) for x,y in zip(a,b))<1e-12
            for j in [0,17,50,87,100,109,150]:
                setval('tick',j)
                a,b=ref[j]
                pct('one',sum(a[1:])/3)
                pct('two',sum(b[1:])/3)
                for i,y in enumerate(b):pct('p'+str(i),y)
                assert value('decision').startswith('Device II falls')==(sum(b[1:])/3<1/9-1e-12)
                ok()
            for key,j in [('reset',0),('half',50),('unit',100)]:
                page.click('#'+key)
                assert int(page.input_value('#tick'))==j
                ok()
            for j in (0,22,50,100,159,257,300):
                setval('wait',j)
                for key in ('staticI','staticII'):pct(key,((2*cos(j*pi/150)+cos(j*pi/50))/3)**2)
            for k in range(1,6):
                setval('copies',k)
                pct('product',9**(-k))
                pct('antisym',(1-9**(-k))/2)
                ok()
            for v,a,n in [(0,0,1),(50,90,2),(100,90,1),(214,42,5),(300,180,8),(300,0,6)]:
                for key,j in [('radius',v),('angle',a),('n',n)]:setval(key,j)
                r=v/100
                c=cos(a*pi/180)
                h=acosh(max(1,cosh(r)**2-c*sinh(r)**2))
                approx('flat',2*r*sin(a*pi/360))
                approx('hyp',h)
                approx('full',2*n*h)
                pct('plus',((1+c)/2)**n)
                pct('minus',((1-c)/2)**n)
                ok()
            page.close()
        browser.close()
        print('All 151 ticks vs direct matrices at four widths, controls, probabilities and distances. PASS.')
print('PASS')
