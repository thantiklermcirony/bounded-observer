"""R193 offline replay. Lean mode requires the pinned Mathlib environment."""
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
lean_report('Transfer','Transfer',21)
lean_report('Energy','Energy',7)
lean_report('Delay','Delay',17)
lean_report('OneRecord','OneRecord',4)
lean_report('FromEcho','FromEcho',3)
lean_report('Contact','Contact',4)
print(len(expected.splitlines()),"files matched. 56 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('apparatus', 'data', 'delay', 'energy', 'rest', 'threshold', 'transfer', 'unidentified'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled193-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in ('Transfer', 'Energy', 'Delay', 'OneRecord', 'FromEcho', 'Contact'):
            run(['lean','-j4','-DwarningAsError=true','-o',str(Path(tmp)/(name+'.olean')),name+'.lean'],name+'-log.txt')

if opt.browser:
    from playwright.sync_api import sync_playwright
    import numpy as np
    U=np.exp(2j*np.pi*np.outer(np.arange(3),np.arange(3))/3)/np.sqrt(3)
    with sync_playwright() as engine:
        browser=engine.chromium.launch(executable_path=str(Path(opt.browser).resolve()),headless=True)
        for width in (320,390,800,1280):
            page=browser.new_page(viewport={'width':width,'height':900})
            errors=[]
            page.on('pageerror',lambda e:errors.append(str(e)))
            page.goto((root/'index.html').as_uri())
            for link in page.locator('a').all():
                assert (root/link.get_attribute('href')).is_file()
            for i in range(3):
                page.locator('[data-step="'+str(i)+'"]').click()
                assert page.locator('[aria-pressed=true]').count()==1
                assert page.locator('[data-step="'+str(i)+'"]').get_attribute('aria-pressed')=='true'
                rows=page.evaluate("""() => {
                  let out=[];
                  for(const a of [30,45,60,89,90,91,120,134,150]){
                    el("angle").value=a;el("angle").dispatchEvent(new Event("input"));
                    for(const t of [0,1.2,4.3,11.17,22.34,27,32]){
                      el("time").value=t;el("time").dispatchEvent(new Event("input"));
                      if(document.documentElement.scrollWidth>innerWidth)throw Error("overflow");
                      if(!el("plot").querySelector("circle"))throw Error("point");
                      out.push([a,t,parseFloat(el("score").innerText)]);
                    }
                  }return out;
                }""")
                assert not errors and len(rows)==63,errors
                for angle,t,shown in rows:
                    z=np.array([1.,1.,1.]) * 1.25**i
                    if i==2:z[2]+=.75**2*np.cos(np.radians(angle))
                    D=np.diag(np.exp(-1j*t*z))
                    f=1-abs(np.trace(U.conj().T@D@U@D.conj().T)/3)**2
                    assert abs(100*f-shown)<.0005001
            page.close()
        browser.close()
    print('189 three-mode comparisons verified at each of four widths.')
print('PASS')
