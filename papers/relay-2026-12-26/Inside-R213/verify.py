"""R213 offline replay. Lean mode requires the pinned Mathlib environment."""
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
reports={'Alignment':20,'Readout':11,'Cost':5,'Record':15,'Weak':10}
for name,count in reports.items():lean_report(name,name+'213',count)
assert sum(reports.values())==61
print(len(expected.splitlines()),"files matched. 61 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('pulse','readout','record','closed','samples','train','radiation','sky','width'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled213-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in reports:
            run(['lean','-j4','-DwarningAsError=true','-o',str(Path(tmp)/(name+'.olean')),name+'.lean'],name+'-log.txt')


if opt.browser:
    from playwright.sync_api import sync_playwright
    import math,sky
    from pulse import lab,transfer
    sky.Z.append(sky.row(90-12.44,187.73))
    bounds=sky.H+[2*sky.ME*1e-6/19.4]
    rows=[sky.check(group,bounds) for group in [sky.G,sky.G+(4,),sky.G+(5,),sky.ALL,tuple(range(7))]]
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
            assert page.locator('#peak').inner_text()=='0.66013'
            assert '8.06 TeV' in page.locator('#skyRead').inner_text()
            for name in ['same','split']:
                page.locator('#'+name).click()
                for j in range(1,7):
                    d=2.**-j
                    vals=page.evaluate("""j=>{el('power').value=j;el('power').dispatchEvent(new Event('input'));return plot()}""",j)
                    assert len(vals)==j+4 and int(page.locator('#sites').inner_text())==j+5
                    s,I,T,M,nu,h=lab(2,1,1,1,1,2,d)
                    b=abs(transfer(nu,T,M)[1]) if name=='split' else 0.
                    for i,(t,r) in enumerate(vals):
                        assert t==2.**(i-2) and abs(r-2*b*abs(math.sin(h*t)))<1e-8
                    peak=max(x[1] for x in vals)
                    assert (peak>3/64)==(name=='split')
                    assert abs(float(page.locator('#peak').inner_text())-peak)<.000005001
                    assert page.evaluate("document.documentElement.scrollWidth<=window.innerWidth")
            data=[list(map(float,line.split()[4:6]+line.split()[7:9])) for line in read('record.txt').splitlines() if ' ripple  point ' in line]
            assert len(data)==4 and page.evaluate('scores')==data
            for pair in range(4):
                page.locator('#pairs button').nth(pair).click()
                assert page.locator('#records td.miss').count()==int(pair==2)
                for idx in range(4):
                    high=bool(pair & (1<<(idx//2))) != (pair==2 and idx==0)
                    assert page.locator('#records td').nth(idx).inner_text().startswith('High' if high else 'Low')
                assert page.evaluate("document.documentElement.scrollWidth<=window.innerWidth")
            for i,(q,v,*_) in enumerate(rows):
                page.locator('#sources button').nth(i).click()
                assert page.evaluate('active')==i
                assert abs(float(page.locator('#qmax').inner_text())/q-1)<.000501
                assert page.locator('#tighter').inner_text()==format(rows[0][0]/q,'.2f')+'×'
                assert page.evaluate("document.documentElement.scrollWidth<=window.innerWidth")
                for ra,dec in [(0,90),(128,-56),(135,45),(187.73,12.44),(360,-90)]:
                    value=page.evaluate('pair=>calcSky(...pair)',[ra,dec])
                    assert abs(value-sky.dot(sky.row(90-dec,ra),v)**2)<q*1.e-12
                page.locator('#sky').click()
                assert 'M87' not in page.locator('#skyRead').inner_text()
            assert not errors,errors
            page.close()
            print(width,'px matched. 12 detector settings, 4 record pairs and 5 maps checked against Python.',flush=True)
        browser.close()
print('R213 replay complete.')
