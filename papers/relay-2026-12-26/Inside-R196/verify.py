"""R196 offline replay. Lean mode requires the pinned Mathlib environment."""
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
lean_report('TwoRadii','TwoRadii',7)
lean_report('Window','Window',9)
lean_report('Single','Single',4)
lean_report('Transport','Transport',7)
lean_report('Carrier','Carrier',4)
lean_report('Opening','Opening',7)
print(len(expected.splitlines()),"files matched. 38 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('window', 'triples', 'carrier', 'protection', 'access', 'record', 'bench', 'drift', 'stencil', 'shell', 'opening'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled196-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in ('TwoRadii', 'Window', 'Single', 'Transport', 'Carrier', 'Opening'):
            run(['lean','-j4','-DwarningAsError=true','-o',str(Path(tmp)/(name+'.olean')),name+'.lean'],name+'-log.txt')


if opt.browser:
    from playwright.sync_api import sync_playwright
    import numpy as np
    with sync_playwright() as pl:
        browser=pl.chromium.launch(executable_path=str(Path(opt.browser).resolve()),headless=True)
        for width in (320,390,800,1280):
            page=browser.new_page(viewport={'width':width,'height':920})
            errors=[]
            page.on('pageerror',lambda e:errors.append(str(e)))
            page.goto((root/'index.html').as_uri())
            for link in page.locator('a').all():
                assert (root/link.get_attribute('href')).is_file()
            for mode in (1,2):
                page.locator('[data-mode="'+str(mode)+'"]').click()
                assert page.locator('[data-mode][aria-pressed=true]').count()==1
                for pos in ['1.5','1.8','2.1','3']:
                    button=page.locator('[data-p="'+pos+'"]')
                    button.click()
                    assert button.get_attribute('aria-pressed')=='true'
                    assert abs(float(page.locator('#P').input_value())-float(pos))<1e-8
                rows=page.evaluate("""() => {
                  let out=[];
                  for(let i=0;i<=150;i++){
                    el('P').value=i/50;el('P').dispatchEvent(new Event('input'));
                    if(document.documentElement.scrollWidth>innerWidth)throw Error('overflow');
                    if(document.querySelectorAll('polyline').length!==2)throw Error('lines');
                    const val=id=>Number(el(id).textContent.replace('−','-'));
                    out.push([i/50,val('score'),val('equal'),el('state').textContent]);
                  }return out;
                }""")
                assert not errors and len(rows)==151,errors
                for P,score,equal,title in rows:
                    # Independent reference by inverting P=2p+R*z(p)*p.
                    R=(mode/2.)**2
                    lo,hi=0.,P/2
                    for _ in range(56):
                        p=(lo+hi)/2
                        z=1/np.sqrt(1+R*(4-mode**2)*p*p)
                        if (2+R*z)*p<P:lo=p
                        else:hi=p
                    def margin(k):return np.hypot(1,2*(P-2*k))+2*np.hypot(1,mode*k)-np.hypot(1,2*P)
                    a,b=margin(p),margin(P/3)
                    assert abs(score-a)<5.01e-6 and abs(equal-b)<5.01e-6
                    assert title==('Too little energy' if a>0 else 'Equal sharing misses it' if b>0 else 'Both splits allow it')
            page.close()
        browser.close()
        print("302 paired energy comparisons and 8 presets verified at each of four widths.")
print("PASS")
