"""R110 offline replay. No access to earlier working directories is needed."""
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
src=read('Bridge.lean')
assert not re.search(r'\b(sorry|axiom|admit|native_decide)\b',src)
log=read('Bridge-log.txt').strip().splitlines()
names=re.findall('(?m)^#print axioms (.*)$',src)
assert len(log)==len(names)==23
assert ['BO110.'+k for k in re.findall('(?m)^theorem (\\w+)',src)]==names
for line,n in zip(log,names):
    assert line.startswith("'"+n+"' ")
    if line.endswith('does not depend on any axioms'):continue
    deps=line.split('depends on axioms: [')[1].rstrip(']').split(', ')
    assert set(deps)<={'propext','Classical.choice','Quot.sound'}
print(len(expected.splitlines()),'files matched. 23 saved dependency reports. Local Markdown links checked.',flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('Main','Through','Clock','Collision','Quantum'):
        run([sys.executable,'-B',name+'/check.py'],name+'/results.txt')
    for name in ('Main/first','Main/spin','Through/reference'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')
if opt.lean:run(['lean','-j4','-DwarningAsError=true','Bridge.lean'],'Bridge-log.txt')
if opt.browser:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pl:
        browser=pl.chromium.launch(executable_path=opt.browser,headless=True)
        for w in (320,390,768,1200):
            page=browser.new_page(viewport={'width':w,'height':970},device_scale_factor=.75)
            errs=[]
            page.on('pageerror',lambda e:errs.append(str(e)))
            page.goto((root/'index.html').as_uri())
            def value(name):return page.locator('#'+name).inner_text()
            def ok():
                assert not errs,errs
                assert page.evaluate('document.documentElement.scrollWidth')<=w
            ok()
            # Compare with analytic extrema, independently of the UI's vertex enumeration.
            import math
            inputs=[(1.49290518539,1.49332091282,7e-8),
                    (1.49290518539,1.49332091282,7e-8),
                    (.0092066,.012291827,1e-9+.0123*.0001/4.9399)]
            for j in (0,1,100,139,140,200,201,343,344,350,400):
                page.locator('#gain').fill(str(j))
                for drift in (0,10,115,119,139,140,200):
                    page.locator('#dr').fill(str(drift))
                    u=j/10**6 if j<=200 else (j-200)/1000
                    v=drift/10**6
                    out=page.locator('article').evaluate_all("""cards=>cards.map(c=>[
                        c.querySelector('.status').innerText,c.querySelector('output').dataset.raw,
                        c.querySelector('output').value,c.querySelectorAll('output')[1].dataset.extent])""")
                    for i,(a,b,r) in enumerate(inputs):
                        m=(a+b)/2
                        d=b-a
                        if i==1:
                            yes=v<(1-u)*(d/2-r)/m
                            R=u*d/2+(1+u)*r+v*m
                        else:
                            yes=u<(d-2*r)/(a+b)
                            R=r+u*(b+r)
                        bound=min(1,(math.pi*R/(2*d))**2)
                        status,raw,printed,extent=out[i]
                        assert status==('Ranges separate' if yes else 'Ranges overlap')
                        assert abs(float(raw)-bound)<1e-11
                        assert -1e-12<=float(printed[:-1])/100-bound<1.01e-7
                        assert abs(float(extent)-1-2*R/d)<1e-8
                    ok()
            for btn,k,dr in [('ideal',0,0),('split',140,0),('common',350,0),('drift',350,140),('reset',350,0)]:
                page.click('#'+btn)
                assert int(page.locator('#gain').input_value())==k
                assert int(page.locator('#dr').input_value())==dr
                assert value('answer') and ('erase' in value('answer'))==(btn=='drift')
                ok()
            for f in page.locator('a').evaluate_all("links=>links.map(x=>x.getAttribute('href'))"):
                assert (root/f).is_file()
            page.close()
        browser.close()
        print('4 widths, 308 settings, 924 reader checks against analytic extrema, presets and local links passed.')
print('PASS')
