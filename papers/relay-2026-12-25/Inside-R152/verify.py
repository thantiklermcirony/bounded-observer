"""R152 offline replay. No access to earlier working directories is needed."""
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
lean_report('Channels', 'Channels', 8)
print(len(expected.splitlines()),"files matched. 8 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('check', 'noise', 'channels'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')
if opt.lean:
    for name in ('Channels',):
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


            import sympy as sy
            for n in range(3,11):
                page.locator('#n').fill(str(n))
                for key,want in [('h',(1,1)),('p',(2,n)),('x',(2,2))]:
                    page.locator('#kind').select_option(key)
                    assert (int(value('f')),int(value('r')))==want
                    assert int(value('num'))==n
                    assert page.locator('.tile').count()==2*n*n
                    x=[1+sy.Rational(i+1,2*n+1) for i in range(2*n)]
                    y=[(3-t)**2 if key=='p' else 1/t for t in x]
                    if key=='x':y[1]+=sy.Rational(1,32*(2*n+1)**2)
                    a=sy.Matrix(n,n,lambda i,j:(y[i]-y[n+j])/(x[n+j]-x[i]))
                    b=a.applyfunc(lambda t:1/t)
                    rr=[m.applyfunc(lambda t:sy.floor(t*1000+sy.Rational(1,2))).rank() for m in [a,b]]
                    assert f'ranks are {rr[0]} and {rr[1]}.' in value('rounded')
                    for i in range(3):
                        cells=page.locator('#pairs tr').nth(i).locator('td').all_text_contents()
                        assert abs(float(cells[1])-float(a[i,0]))<=.000000501
                        assert abs(float(cells[2])-float(b[i,0]))<=.000000501
                    ok()
            page.close()
        browser.close()
        print('Four widths, 24 tables per width, exact and rounded ranks, three displayed pairs each. PASS')
print('PASS')
