"""R195 offline replay. Lean mode requires the pinned Mathlib environment."""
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
lean_report('Scales','Scales',6)
lean_report('Floor','Floor',8)
lean_report('Sparse','Sparse',4)
print(len(expected.splitlines()),"files matched. 25 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('spectrum','scale','floor','collision','readout','collider','retain'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled195-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in ('TwoRadii', 'Scales', 'Floor', 'Sparse'):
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
            for mode in range(3):
                page.locator('[data-mode="'+str(mode)+'"]').click()
                assert page.locator('[data-mode][aria-pressed=true]').count()==1
                for pos in ['0','0.5','cross','1']:
                    button=page.locator('[data-s="'+pos+'"]')
                    button.click()
                    assert button.get_attribute('aria-pressed')=='true'
                    val = float(page.locator('#slope').input_value())
                    assert abs(val-(np.sqrt(25/29) if pos=='cross' else float(pos)))<1e-8
                rows=page.evaluate("""() => {
                  let out=[];
                  for(let i=0;i<=100;i++){
                    el('slope').value=i/100;el('slope').dispatchEvent(new Event('input'));
                    if(document.documentElement.scrollWidth>innerWidth)throw Error('overflow');
                    if(document.querySelectorAll('polyline').length!==2)throw Error('lines');
                    out.push([i/100,Number(el('score').textContent)]);
                  }return out;
                }""")
                assert not errors and len(rows)==101,errors
                for t,score in rows:
                    freqs=[]
                    for m,q in ((1,.36 if mode==2 else .96),(2,.36)):
                        if m==2 and mode==1:continue
                        d=np.array([[1,t*np.sqrt(q)],[t*np.sqrt(q),1]])
                        f=np.linalg.inv(np.linalg.cholesky(d))
                        freqs.extend(np.linalg.eigvalsh(f@np.diag([m,-m])@f.T))
                    z=np.asarray(freqs)**(-2.)
                    assert abs(score-np.exp(np.mean(np.log(z)))/np.mean(z))<5.1e-7
            page.close()
        browser.close()
        print("303 spectral readings and 12 preset selections verified at each of four widths.")
print("PASS")
