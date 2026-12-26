"""R200 offline replay. Lean mode requires the pinned Mathlib environment."""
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
lean_report('Motion','Motion',5)
lean_report('Record','Record',8)
lean_report('Transfer','Transfer',4)
lean_report('Weight','Weight',5)
print(len(expected.splitlines()),"files matched. 22 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('collision','finite','weight','anisotropy','soft','evidence'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled200-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in ('Motion','Record','Transfer','Weight'):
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
            import math
            for mode in ('bound','root','extra'):
                page.locator('[data-mode="'+mode+'"]').click()
                assert page.locator('[aria-pressed=true]').count()==1
                assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
                if mode=='bound':
                    assert page.locator('#center').is_disabled() and page.locator('#split').is_disabled()
                    assert page.locator('#ratio').inner_text()=='> 1.212'
                    assert page.locator('#an').inner_text()=='> 0.00410206'
                    assert page.locator('#tn').inner_text()=='< 0.00338424'
                    continue
                rows=page.evaluate("""() => {
                 const out=[];
                 for(let u=20;u<=75;u++){
                    el('center').value=u;
                    for(let i=2;i<=18;i++){
                        el('split').value=i;el('split').dispatchEvent(new Event('input'));
                        const v=solve();
                        out.push([u,i,v.t,...['ratio','an','tn','P','E'].map(x=>Number(el(x).textContent))]);
                    }
                 }
                 return out;
                }""")
                assert len(rows)==952
                k=.2 if mode=='extra' else 0.
                def energy(p):return math.sqrt(1+p*p)+.5*k*p*p
                def velocity(p):return p*(1/math.sqrt(1+p*p)+k)
                def F(cosh):
                    x=math.acosh(cosh)
                    return x/math.tanh(x)-1
                for u,i,t,rat,A,B,tot,val in rows:
                    p=u/100
                    r=i/100
                    q=math.hypot(t,p)
                    assert t>0 and abs(tot-2*p)<1e-10
                    assert abs(2*energy(q)-energy(p-r)-energy(p+r))<1e-11
                    assert abs(val-energy(q))<5.1e-8
                    a,b=velocity(p-r),velocity(p+r)
                    v=velocity(q)
                    x=F((1-a*b)/math.sqrt((1-a*a)*(1-b*b)))
                    y=F(1+2*(v*t/q)**2/(1-v*v))
                    assert abs(A-x)<5.01e-9 and abs(B-y)<5.01e-9
                    assert abs(rat-x/y)<5.01e-5
                    if mode=='root':assert abs(x/y-1)<1e-9
                    else:assert x>y
            assert not errors,errors
            page.close()
        browser.close()
        print('1904 model settings and one bounded example verified at each of four widths.')
print('PASS')
