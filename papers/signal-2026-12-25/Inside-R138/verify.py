"""R138 offline replay. No access to earlier working directories is needed."""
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
lean_report('Resonance/Resonance', 'Resonance', 8)
lean_report('Motion/Motion', 'Motion', 13)
print(len(expected.splitlines()),"files matched. 21 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('Resonance/check', 'Spectrum/check', 'Clock/check', 'Motion/check', 'Time/check', 'Model/check', 'Moment/check', 'Evidence/check', 'Evidence/middle', 'Choice/check'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')
if opt.lean:
    for name in ('Resonance/Resonance', 'Motion/Motion'):
        run(['lean','-j4','-DwarningAsError=true',name+'.lean'],name+'-log.txt')
def check_both(page):
    def out(k):return page.locator('#tw-'+k).text_content()
    for k,val in [('b','-20'),('c','-5 to +10'),('a','+20')]:
        page.click('#tw-'+k)
        assert out('delta')==val+' percentage points'
    for m,x,y in [(0,0,100),(0,80,60),(0,61,100),(16,84,51),(20,40,40),(20,80,80),(1,59,92)]:
        for key,n in [('missing',m),('leave',x),('stay',y)]:
            page.locator('#tw-'+key).fill(str(n))
        assert out('l')==f'{x} / 100' and out('s')==f'{y} / 100'
        lo=min(x,y)-60
        def sign(a):return '+'+str(a) if a>0 else str(a)
        assert out('delta').split(' percentage')[0]==sign(lo)+(f' to {sign(lo+m)}' if m else '')
        assert out('answer').startswith('Both' if lo>0 else 'At least' if lo+m<0 else 'These' if lo+m==0 else 'Missing')
    page.click('#tw-a')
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


            from math import sqrt
            for n in [0,15,30,60,80,95]:
                page.locator('#speed').fill(str(n))
                rate=sqrt(1-(n/100)**2)
                assert abs(float(value('rate'))-rate)<.00051
                assert abs(float(value('energy').split('/')[-1])-32/rate)<.051
                ok()
            for i,omega in enumerate([3.,4.5,8.25]):
                page.click('#pair'+str(i))
                assert float(value('omega'))==omega
                assert value('miss')==['0.000','0.000','1.340'][i]
                ok()
            num=read("Time/check.txt").splitlines()
            for j in range(1,6):
                page.locator('#sample').fill(str(j))
                assert int(value('period'))==4*j
                for item,line in [('orig',num[-2]),('changed',num[-1])]:
                    assert value(item)==line.split()[2+j]
                ok()
            page.goto((root/'Choice/index.html').as_uri())
            links(root/'Choice')
            check_both(page)
            ok()
            page.close()
        browser.close()
        print('Four widths. Six speeds, three pairs, five sampled times and the IDA comparison passed.')
print('PASS')
