"""R216 offline replay. Lean mode requires the pinned Mathlib environment."""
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
reports={'Band':9,'Pair':9,'Radar':10,'Law':10,'Local':6}
for name,count in reports.items():lean_report(name,name+'216',count)
assert sum(reports.values())==44
print(len(expected.splitlines()),"files matched. 44 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('bounds','beats','curve','test'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled216-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in reports:
            run(['lean','-j4','-DwarningAsError=true','-o',str(Path(tmp)/(name+'.olean')),name+'.lean'],name+'-log.txt')


if opt.browser:
    from playwright.sync_api import sync_playwright
    from test import forecast
    from math import sqrt
    with sync_playwright() as pl:
        browser=pl.chromium.launch(executable_path=str(Path(opt.browser).resolve()),headless=True)
        for width in (320,390,800,1280):
            page=browser.new_page(viewport={'width':width,'height':920})
            errors=[]
            page.on('pageerror',lambda e:errors.append(str(e)))
            page.goto((root/'index.html').as_uri())
            for link in page.locator('a').all():
                assert (root/link.get_attribute('href')).is_file()
            assert page.evaluate("document.documentElement.scrollWidth<=window.innerWidth")
            for i,b in enumerate((0.,.5,sqrt(4/7),.8)):
                page.locator('#shortcuts button').nth(i).click()
                assert page.locator('#shortcuts button').nth(i).get_attribute('aria-pressed')=='true'
                assert page.locator('#match').inner_text().startswith(('A matched','A matched','The edge','The two')[i])
                assert page.evaluate("document.documentElement.scrollWidth<=window.innerWidth")
            data=page.evaluate("""()=>{
                let data=[];
                for(let k=0;k<=90;k++){
                    el('speed').value=k;el('speed').dispatchEvent(new Event('input'));
                    data.push(['band','z','j','box','measured','centre','match'].map(id=>el(id).textContent));
                }
                return data;
            }""")
            for i,(band,z,j,box,d,c,m) in enumerate(data):
                s=(i/100)**2
                f=(1-s/4)/(1-s)
                ref,lower,upper,err,gain=forecast([sqrt(1-s),sqrt(1-s/4)],[3-s,12-s],.25,1,10**10)
                assert err<gain and abs(float(z)-ref)<.000501
                assert d==c and abs(float(d)-f)<.000501
                assert abs(float(j)-64*f**4)<.00501
                assert m.startswith('A matched' if i<=75 else 'The two')
                lo,hi=map(float,band.split(' – '))
                assert abs(lo-sqrt(f/2))<.000501 and abs(hi-sqrt(2*f))<.000501
                lo,hi=map(float,box.split(' to '))
                assert lo<=lower<=upper<=hi and lower-lo<.01001 and hi-upper<.01001
            for n in range(9):
                page.locator('#settings button').nth(n).click()
                assert ('1.000000' if n<8 else '0.993878') in page.locator('#answer').inner_text()
            assert not errors,errors
            assert page.evaluate("document.documentElement.scrollWidth<=window.innerWidth")
            page.close()
        browser.close()
    print('Browser at 4 widths. Each checked 91 speeds, 4 presets including the cutoff, 9 directions.')
print('R216 replay complete.')
