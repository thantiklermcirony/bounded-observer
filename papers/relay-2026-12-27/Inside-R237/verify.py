"""R237 offline replay. Lean mode requires the pinned Mathlib environment."""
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
reports={'Record':21}
for name,count in reports.items():lean_report(name,name+'237',count)
assert sum(reports.values())==21
print(len(expected.splitlines()),"files matched. 21 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('deadline','growth','geometry','lattice','rate'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled237-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in reports:
            run(['lean','-j4','-DwarningAsError=true','-o',str(Path(tmp)/(name+'.olean')),name+'.lean'],name+'-log.txt')


for link in re.findall(r'href="([^"]+)"',read("index.html")):
    assert (root/link).is_file() and (root/link).resolve().is_relative_to(root)
for p in root.glob("*.md"):
    cols=None
    for line in read(p).splitlines():
        if line.startswith('|'):
            if cols is None:cols=line.count('|')
            assert cols==line.count('|'),(p,line)
        else:cols=None
print("Local links match.",flush=True)
if opt.browser:
    import math
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pl:
        browser=pl.chromium.launch(executable_path=opt.browser,headless=True)
        for width in (320,390,800,1280):
            page=browser.new_page(viewport={'width':width,'height':900})
            errors=[]
            page.on('pageerror',lambda e:errors.append(str(e)))
            page.goto((root/'index.html').as_uri())
            vals=page.evaluate("""() => {
                const r=id=>document.getElementById(id), a=[];
                for(let j=0;j<=500;j+=5){
                   r('t').value=j;r('t').dispatchEvent(new Event('input'));
                   a.push([j,parseFloat(r('p').textContent),parseFloat(r('q').textContent)])
                }
                return a;
            }""")
            for j,p,q in vals:
                b=2*math.pi**2*(j/1000)**2
                assert abs(p-50*(1+math.sqrt(-math.expm1(-b))))<.00501
                assert abs(q-(100-50*math.exp(-b)))<.00501
            for menu,ratio in [('hidden',math.log(2)),('known',math.log(4/3))]:
                page.locator('#'+menu).click()
                assert page.locator('#'+menu).get_attribute('aria-pressed')=='true'
                rows=page.evaluate("""() => {
                  const r=id=>document.getElementById(id), out=[];
                  for(let j=3;j<=24;j++){
                    r('n').value=j;r('n').dispatchEvent(new Event('input'));
                    if(document.documentElement.scrollWidth>innerWidth)throw Error('overflow')
                    out.push([j,...['area','flat','hyp','sphere'].map(k=>r(k).textContent)])
                  }
                  return out;
                }""")
                for j,area,flat,hyp,sph in rows:
                    a=math.hypot(2**j,1)*ratio/(2*math.pi)
                    assert abs(float(area)-a)<.000501
                    assert abs(float(flat)-math.sqrt(a/math.pi))<.000501
                    assert abs(float(hyp)-math.acosh(1+a/(2*math.pi)))<.000501
                    if a>4*math.pi:
                        assert sph=='Too small'
                    else:
                        assert abs(float(sph.split()[-1])-math.acos(1-a/(2*math.pi)))<.000501
            assert len(vals)==101 and len(rows)==22 and not errors,errors
            page.close()
            print('Browser',width,'px. 101 paired probabilities and 44 area comparisons passed.')
        browser.close()
print("R237 replay complete.")
