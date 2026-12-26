"""R223 offline replay. Lean mode requires the pinned Mathlib environment."""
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
reports={'Web':14}
for name,count in reports.items():lean_report(name,name+'223',count)
assert sum(reports.values())==14
print(len(expected.splitlines()),"files matched. 14 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('exchange','web','pressure','ring','clocks','stability','local'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled223-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in reports:
            run(['lean','-j4','-DwarningAsError=true','-o',str(Path(tmp)/(name+'.olean')),name+'.lean'],name+'-log.txt')




if opt.browser:
    from playwright.sync_api import sync_playwright
    from math import sin,cos,pi,sqrt,radians,sinh
    def calc(t,a):
        t,a=map(radians,(t,a))
        cost=0
        dark=0
        for j in range(24):
            x,y=cos(pi*j/12),sin(pi*j/12)
            X=x*cos(t)*cos(a)-y*sin(a)
            Y=x*cos(t)*sin(a)+y*cos(a)
            Z=-x*sin(t)
            z=max(X+Y+Z,X-Y-Z,Y-X-Z,Z-X-Y)
            cost+=z
            dark+=int(z*2*pi*7.112>149.2e-9*299792458)
        return (cost*2*7.112*sin(pi/24)-.045*(8*sqrt(2)+2*sqrt(3)))*1e9/299792458,dark
    with sync_playwright() as pl:
        browser=pl.chromium.launch(executable_path=str(Path(opt.browser).resolve()),headless=True)
        for width in (320,390,800,1280):
            page=browser.new_page(viewport={'width':width,'height':950})
            errors=[]
            page.on('pageerror',lambda e: errors.append(str(e)))
            page.goto((root/'index.html').as_uri())
            def slider(id,value):
                page.locator('#'+id).evaluate("(node,v)=>{node.value=v;node.dispatchEvent(new Event('input'))}",value)
            for title,t,a in (('axis',0,0),('edge',90,45),('reset',34,23),('',76,49),('',40,56)):
                if title:page.locator('#'+title).click()
                else:
                    slider('tilt',t)
                    slider('turn',a)
                value,dark=calc(t,a)
                assert value>154.1 and abs(float(page.locator('#time').inner_text().split()[1])-value)<.0051
                assert page.locator('#counts').inner_text().startswith(str(dark)+' ')
                assert page.evaluate('document.documentElement.scrollWidth')<=width
            for i in range(7):
                page.locator('#direction').select_option(str(i))
                for u in (5,30,65):
                    slider('step',u)
                    expected=0 if i<6 else 2*sinh(u/100)**3
                    assert abs(float(page.locator('#difference').inner_text())-expected)<5.01e-8
                    assert page.evaluate('document.documentElement.scrollWidth')<=width
            for a in page.locator('a').all(): assert (root/a.get_attribute('href')).is_file()
            assert not errors,errors
            page.close()
            print('Browser',width,'five orientations, seven directions, three step sizes passed.',flush=True)
        browser.close()
print('R223 replay complete.')
