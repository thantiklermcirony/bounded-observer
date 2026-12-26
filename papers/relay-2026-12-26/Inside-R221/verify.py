"""R221 offline replay. Lean mode requires the pinned Mathlib environment."""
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
reports={'Record':11}
for name,count in reports.items():lean_report(name,name+'221',count)
assert sum(reports.values())==11
print(len(expected.splitlines()),"files matched. 11 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('spectrum','colour','clock','local','relational','hold','thermal'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled221-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in reports:
            run(['lean','-j4','-DwarningAsError=true','-o',str(Path(tmp)/(name+'.olean')),name+'.lean'],name+'-log.txt')


if opt.browser:
    from playwright.sync_api import sync_playwright
    from spectrum import contact,mp,exact
    mp.mp.dps=74
    def edited(n,t):
        H=mp.zeros(2*n-1)
        for k in range(1,2*n-1):
            H[k,k-1]=1
            H[k-1,k]=-1
        L=mp.expm(t*H)[n:,:n]
        return list(mp.eigsy(L*L.T,eigvals_only=True))[::-1]+[0]
    with sync_playwright() as pl:
        browser=pl.chromium.launch(executable_path=str(Path(opt.browser).resolve()),headless=True)
        for width in (320,390,800,1280):
            page=browser.new_page(viewport={'width':width,'height':950})
            errors=[]
            page.on('pageerror',lambda e:errors.append(str(e)))
            page.goto((root/'index.html').as_uri())
            for link in page.locator('a').all():
                assert (root/link.get_attribute('href')).is_file()
            for n in (2,3,4):
                for j in range(5):
                    page.evaluate("([n,j])=>{$('n').value=n;$('t').value=j;cut=false;update()}",[n,j])
                    assert page.evaluate("document.documentElement.scrollWidth<=window.innerWidth")
                    assert page.locator('#tiers .tier').count()==n
                    if width==320:
                        T=mp.mpf(2)**j/10
                        q=contact(n,T)
                        refs=[q,edited(n,T)]
                        stored=page.evaluate("([n,j])=>[grid[n][j],broken[n][j]]",[n,j])
                        for i in (0,1):
                            assert all(abs(x-y)<=abs(y)*1e-13 for x,y in zip(stored[i],refs[i]))
                        for c in (n,n+1,2*n-1,int(mp.ceil(n/q[-1]))):
                            value=page.evaluate("([n,j,m])=>prob(grid[n][j],m)",[n,j,float(c)])
                            assert abs(value-exact(q,c))<2e-10
                        m=page.evaluate("([n,j])=>need(grid[n][j])",[n,j])
                        assert exact(q,int(m))>=.95-2e-10 and exact(q,int(m)-1)<=.95+2e-10
            page.locator('#cut').click()
            assert page.locator('#prob').inner_text()=='0%' and page.locator('#reach').is_disabled()
            page.locator('#reset').click()
            page.locator('#reach').click()
            assert page.locator('#prob').inner_text()=='95.00%'
            page.locator('#half').click()
            assert float(page.locator('#prob').inner_text().strip('%'))<1
            assert not errors, errors
            print('Offline display, 15 settings and controls passed at width',width,flush=True)
            page.close()
        browser.close()
    print('All displayed spectra and 95% budgets cross-checked at 74 digits.')
print('R221 replay complete.')
