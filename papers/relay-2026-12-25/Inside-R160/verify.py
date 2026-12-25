"""R160 offline replay. No access to earlier working directories is needed."""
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
lean_report('ReturnBand', 'ReturnBand', 12)
print(len(expected.splitlines()),"files matched. 12 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('return_test', 'untagged'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')
if opt.lean:
    for name in ('ReturnBand',):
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


            import return_test as rt
            from math import pi,ceil,sqrt
            T=8*pi/3
            for tag in ['3','1']:
                page.select_option('#tag',tag)
                for i in range(1,11):
                    page.locator('#r').fill(str(i))
                    r=2**i
                    assert int(value('step'))==r
                    u=sqrt(1+r*r)
                    M=ceil(T*(2*u+.75)/pi)+1
                    for s in 'ab':
                        y=[.5,-.25,-.25] if s=='b' and tag=='3' else [0,0,0]
                        e=[v+sign*u for sign in [-1,1] for v in y]
                        probs=[rt.power(e,t) for t in [.4/r,.8/r,T]]+[rt.mean(e,T,M)]
                        for j,z in enumerate(probs):
                            assert abs(float(value(s+str(j))[:-1])-100*z)<.000501
                    ok()
            page.click('#mid')
            assert value('v1').split()[1]!=value('v2').split()[1]
            page.click('#end')
            assert value('v1').split()[1]==value('v2').split()[1]
            ok()
            for n in range(2,33):
                page.locator('#size').fill(str(n))
                assert abs(float(value('cost').split()[0])-(n+1)/n)<.000051
                ok()
            page.close()
        browser.close()
        print('Four widths. 160 probabilities per width, both buttons, full and incomplete tags, 31 dimensions. PASS')
print('PASS')
