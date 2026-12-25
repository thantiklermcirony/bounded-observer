"""R151 offline replay. No access to earlier working directories is needed."""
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
lean_report('Mirror', 'Mirror', 25)
print(len(expected.splitlines()),"files matched. 25 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('check', 'geometry', 'balance', 'quantum', 'band', 'margin', 'spectra'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')
if opt.lean:
    for name in ('Mirror',):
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


            from fractions import Fraction as F
            from math import hypot
            for i in range(40,101):
                page.locator('#speed').fill(str(i))
                X=[F(1,4),F(1),F(5,4),F(3,2)]
                def gain(x,y):
                    z=(x*y-1)/(x*y+1)
                    return (F(i,100)-z)/(z+1)
                a,b,c,d=X
                g1,g2,g3,g4=gain(a,c),gain(b,d),gain(a,d),gain(b,c)
                assert abs(float(value('ratio'))-float(g1*g2/(g3*g4)))<=.000005001
                assert abs(float(value('forecast'))-float(g3*g4/g1))<=.00005001
                for f,g in zip(['ac','bd','ad','bc'],[g1,g2,g3,g4]):
                    assert abs(float(value(f))-float(g))<=.00005001
                ok()
            for k in ('fast','slow'):
                page.locator('#'+k).click()
                assert value('read')==('1.00' if k=='fast' else '0.50')
            for i in range(0,101,5):
                page.locator('#shift').fill(str(i))
                T=[-1,-.25,.5,1.25]
                E=[2*hypot(1,t)+hypot(1,t+i/100) for t in T]
                def g(a,b):
                    dp=3*(T[b]-T[a])
                    de=E[b]-E[a]
                    return (dp-de)/(dp+de)
                x=100*(g(0,2)*g(1,3)/(g(0,3)*g(1,2))-1)
                assert abs(float(value('delta')[:-1])-x)<.000501
                ok()
            for k,n in [('move','1.00'),('home','0.00')]:
                page.locator('#'+k).click()
                assert value('offset')==n
            for k,y,z in [('one','0.7086','6.9865'),('none','0.0903','6.9865'),('all','1.9380','30.6667')]:
                page.locator('#'+k).click()
                assert value('two')==y and value('three')==z
                ok()
            page.close()
        browser.close()
        print('Four widths, 61 signal slopes, 21 translated lines and seven presets passed.')
print('PASS')
