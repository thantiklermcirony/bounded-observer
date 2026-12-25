"""R189 offline replay. Lean mode requires the pinned Mathlib environment."""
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
lean_report('LoadClock','LoadClock',39)
print(len(expected.splitlines()),"files matched. 39 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('budget','reflection','constraint','local','static'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled189-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in ('LoadClock',):
            run(['lean','-j4','-DwarningAsError=true','-o',str(Path(tmp)/(name+'.olean')),name+'.lean'],name+'-log.txt')
if opt.browser:
    import math
    from playwright.sync_api import sync_playwright
    def check(e,k,record,bit,lo,hi,mode):
        a=e-3.0
        b=(2*a+1)**2/(5*(a*a+1))
        s=min(1,(1+b)*.5+5/8192)
        # Independent complex reflection coefficients at the two contacts.
        z=1j*k
        r0=-(3.2+z)/(3.2-z)
        r1=-(320+z)/(320-z)
        d=abs(r0-r1)/2
        lower=((d*math.sqrt(.99998)-.0021)/1.000001)**2
        upper=min(1,((d*math.sqrt(s)+.0021)/.999999)**2)
        assert abs(record/100-b)<=.000050001
        for val,ref in [(bit/100,s),(hi/100,upper),(lower,lo/100)]:
            assert -1e-12<=val-ref<.00010001,(val,ref)
        expected='An exact ring copy exists' if e==5 else ('The bounds separate' if lo>hi else 'The bounds overlap')
        assert mode==expected
    with sync_playwright() as p:
        browser=p.chromium.launch(executable_path=str(Path(opt.browser).resolve()),headless=True)
        for width in (320,390,810,1280):
            page=browser.new_page(viewport={'width':width,'height':900})
            errors=[]
            page.on('pageerror',lambda e:errors.append(str(e)))
            page.goto((root/'index.html').as_uri())
            for link in page.locator('a').all():
                assert (root/link.get_attribute('href')).is_file()
            for i,n in enumerate(('3.75','4.25','5.00')):
                page.locator('button').nth(i).click()
                assert page.locator('#amount').inner_text()==n
            for d in page.locator('details summary').all():d.click()
            rows=page.evaluate("""() => {
              let rows=[];
              for(let j=0;j<=125;j++)for(const k of [32,32.37,33,33.69,34]){
                let e=3.75+j/100;
                el('energy').value=e;el('speed').value=k;
                el('speed').dispatchEvent(new Event('input'));
                if(document.documentElement.scrollWidth>window.innerWidth)throw Error('overflow');
                rows.push([e,k,...['record','bit','low','high'].map(id=>parseFloat(el(id).textContent)),el('verdict').textContent]);
              }
              return rows;
            }""")
            assert len(rows)==630 and not errors
            for row in rows:check(*row)
            page.close()
        browser.close()
    print('630 settings per width matched stationary and complex reflection values at four widths.')
print('PASS')
