"""R159 offline replay. No access to earlier working directories is needed."""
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
lean_report('Patch', 'Patch', 20)
print(len(expected.splitlines()),"files matched. 20 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('check', 'trial', 'local', 'scale', 'dual', 'width', 'evidence', 'witness'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')
if opt.lean:
    for name in ('Patch',):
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


            from math import pi,cos,acos
            rows=[s.split() for s in read('trial.txt').splitlines()[2:8]]
            for j in range(2,11):
                page.locator('#blocks').fill(str(j))
                assert int(value('m'))==j
                assert abs(float(value('mult').split()[0])-1/cos(pi/(j+1)))<.00000501
                assert page.locator('svg rect').count()==2*j
                ok()
            for m,n,a,b,c,_ in rows:
                page.select_option('#spec',m)
                page.click('#n'+n)
                assert [value(k) for k in ['a','b','out']]==[a,b,c]
                ok()
            def q(i,e):
                a=acos(2*(float(rows[i][4])-e)-1)**2
                b=acos(2*(float(rows[i+3][4])+e)-1)**2
                return a/(b-a)
            for j in range(1,101):
                e=j/10000
                page.locator('#err').fill(str(e))
                u=q(2,e)-4*q(1,-e)+3*q(0,e)
                assert abs(float(value('upper'))-u)<.00000051
                assert value('verdict').startswith('Zero excluded')==(u<0)
                ok()
            page.close()
        browser.close()
        print('Four widths, 9 patch sizes, six settings and 100 tolerances per width. PASS')
print('PASS')
