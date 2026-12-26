"""R199 offline replay. Lean mode requires the pinned Mathlib environment."""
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
lean_report('Witness','Witness',8)
lean_report('Velocity','Velocity',7)
lean_report('Window','Window',7)
lean_report('Threshold','Threshold',6)
print(len(expected.splitlines()),"files matched. 28 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('velocity','witness','window','threshold','recoil','inclusive','distance'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled199-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in ('Witness','Velocity','Window','Threshold'):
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
            for mode in ('110','200','400'):
                page.locator('[data-t="'+mode+'"]').click()
                assert page.locator('[aria-pressed=true]').count()==1
                assert page.locator('#tol').input_value()==mode
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
            rows=page.evaluate("""() => {
              const out=[];
              for (let val=110; val<=500; val++){
                el('tol').value=val; el('tol').dispatchEvent(new Event('input'));
                const ranges=[...document.querySelectorAll('.num')].map(n=>n.textContent);
                const centers=[...document.querySelectorAll('circle')].map(c=>c.cy.baseVal.value);
                out.push([el('read').textContent,el('result').textContent,ranges,centers]);
              }return out;
            }""")
            assert len(rows)==391
            changes=[]
            for t,(txt,status,ranges,centers) in enumerate(rows,110):
                assert abs(float(txt)-t/1e6)<1e-10
                assert len(centers)==3 and abs(centers[0]-centers[2])<1e-4 and centers[1]>centers[0]
                p=np.array([386693,740794,972218])/1.e6
                u=np.array([23,43,55])/100.
                l=(p-1.e-6)**2
                h=(p+1.e-6)**2
                a=l/(u+t*1.e-6)**2
                b=h/(u-t*1.e-6)**2
                limits=[((a[j]-b[i])/(h[j]-l[i]),(b[j]-a[i])/(l[j]-h[i]))
                      for i,j in [(0,1),(1,2),(0,2)]]
                for st,pair in zip(ranges,limits,strict=True):
                    assert max(abs(float(x)-y) for x,y in zip(st.split(' – '),pair,strict=True))<5.01e-6
                exclude=max(pair[0] for pair in limits)>min(pair[1] for pair in limits)
                assert status==('Excluded' if exclude else 'Inconclusive')
                if not exclude:changes.append(t)
            assert changes==list(range(changes[0],501)) and 200<changes[0]<400
            assert not errors,errors
            page.close()
        browser.close()
        print('391 tolerance settings at each of four widths and three presets checked.')
        print('First inconclusive slider value',changes[0],'millionths.')
print("PASS")
