"""R197 offline replay. Lean mode requires the pinned Mathlib environment."""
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
lean_report('Continuation','Continuation',3)
lean_report('Profiles','Profiles',5)
lean_report('Common','Common',6)
lean_report('Reading','Reading',5)
lean_report('Imitation','Imitation',3)
print(len(expected.splitlines()),"files matched. 22 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('algebra', 'five', 'soft', 'current', 'device', 'reading', 'imitate'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled197-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in ('Continuation', 'Profiles', 'Common', 'Reading', 'Imitation'):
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
            for mode in ('0.01','0.005','0.001'):
                page.locator('[data-mode="'+mode+'"]').click()
                assert page.locator('[data-mode][aria-pressed=true]').count()==1
                for pos in ['1.7','1.72','edge','1.73']:
                    button=page.locator('[data-p="'+pos+'"]')
                    button.click()
                    assert button.get_attribute('aria-pressed')=='true'
                    if pos=='edge':
                        assert page.locator('#state').inner_text()=='At threshold'
                        assert float(page.locator('#gap').inner_text())==0
                    else:assert abs(float(page.locator('#P').input_value())-float(pos))<1e-8
                rows=page.evaluate("""() => {
                  let out=[];
                  for(let i=0;i<=220;i++){
                    el('P').value=1.68+i*.00025;el('P').dispatchEvent(new Event('input'));
                    if(document.documentElement.scrollWidth>innerWidth)throw Error('overflow');
                    if(document.querySelectorAll('polyline').length!==2)throw Error('lines');
                    const val=id=>Number(el(id).textContent);
                    out.push([val('read'),val('score'),val('equal'),val('gap')]);
                  }return out;
                }""")
                assert not errors and len(rows)==221,errors
                for i,(P,score,bound,gap) in enumerate(rows):
                    assert abs(P-(1.68+i*.00025))<1e-8
                    # Solve the recoil condition. The page solves for the velocity instead.
                    lo,hi=0.,P
                    for _ in range(54):
                        q=(lo+hi)/2
                        p=(P-q)/2
                        if 4*q/np.hypot(1,2*q)<p/np.hypot(1,p):lo=q
                        else:hi=q
                    mu=np.hypot(1,2*q)+2*np.hypot(1,p)-np.hypot(1,2*P)
                    eta=float(mode)
                    def cap(z):
                        # Direct integral by a primitive with width rescaling
                        return 1/(1+.02*np.pi/eta*(np.arctan((z+1/48)/eta)-np.arctan(z/eta)))
                    assert abs(mu-gap)<5.01e-8
                    assert abs(score-cap(mu))<5.01e-7
                    assert abs(bound-max(cap(mu+.0005),cap(mu-.0005)))<5.01e-7
            page.close()
        browser.close()
        print("663 paired score comparisons and 12 presets verified at each of four widths.")
print("PASS")
