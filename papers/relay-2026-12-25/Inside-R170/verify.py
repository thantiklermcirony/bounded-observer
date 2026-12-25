"""R170 offline replay. Lean mode requires the pinned Mathlib environment."""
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
lean_report('Orbit', 'Orbit', 7)
lean_report('Edge', 'Edge', 8)
lean_report('Work', 'Work', 4)
lean_report('Ray', 'Ray', 5)
lean_report('RestTest', 'RestTest', 6)
print(len(expected.splitlines()),"files matched. 30 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('rest', 'exchange', 'reach', 'mixed', 'compatible', 'tilted', 'acceleration', 'recoil'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled170-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in ('Orbit','Edge','Work','Ray','RestTest'):
            run(['lean','-j4','-DwarningAsError=true','-o',str(Path(tmp)/(name+'.olean')),name+'.lean'],name+'-log.txt')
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

            for f in page.locator('a').evaluate_all("links=>links.map(x=>x.getAttribute('href'))"):
                assert (root/f).is_file() and (root/f).resolve().is_relative_to(root)
            rows=page.evaluate('''() => {
              const rows=[], el=k=>document.getElementById(k), m=el("range");
              for(let r=50;r<=99;r++){
                el('reach').value=r;
                for(let c=0;c<=99;c++){
                  el("cost").value=c;el("cost").dispatchEvent(new Event("input"));
                  rows.push([r,c,m.dataset.low,m.dataset.high,el("verdict").textContent.includes("passes")]);
                }
              }
              return rows;
            }''')
            assert len(rows)==5000
            for i,j,a,b,passed in rows:
                if i>j:
                    assert abs(float(a)-100*(i-j)/(10000-i*j))<1e-12
                    assert abs(float(b)-100/i)<1e-12
                else:
                    assert a==b==''
                assert passed==(j*(500-4*i)>=100*(5*i-400))
            rows=page.evaluate('''() => {
              const rows=[], el=k=>document.getElementById(k);
              for(let i=0;i<=50;i++){
                el("step").value=i;el("step").dispatchEvent(new Event('input'));
                rows.push([i,...["transfer","target","buffer","net"].map(s=>+el(s).dataset.value),document.documentElement.scrollWidth]);
              }
              return rows;
            }''')
            assert len(rows)==51
            for i,m,t,e,d,width in rows:
                h=i/100
                assert width<=w and abs(m-2*h*h)<1e-10 and abs(d-t+e)<1e-10
                assert abs(t-2*(5-((1+(2+h)**2)*(1+(2-h)**2))**.5))<1e-10
                assert abs(e-2*((2*(1+h**4))**.5-2**.5))<1e-10
            for preset,want in [('base','passes'),('weak','passes'),('kill','fails'),('edge','passes')]:
                page.click('#'+preset)
                assert want in value('verdict')
                ok()
            page.press('#reach','ArrowRight')
            assert 'fails' in value('verdict')
            ok()
            page.close()
        browser.close()
        print('5000 reach and price pairs, 51 split sizes, presets and keyboard at each of four widths. PASS.')
print('PASS')
