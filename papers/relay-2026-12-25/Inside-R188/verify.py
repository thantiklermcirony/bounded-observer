"""R188 offline replay. Lean mode requires the pinned Mathlib environment."""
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
lean_report('ProbeClock','ProbeClock',24)
print(len(expected.splitlines()),"files matched. 24 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('spectrum','carrier','rigid','autonomy','guard'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled188-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in ('ProbeClock',):
            run(['lean','-j4','-DwarningAsError=true','-o',str(Path(tmp)/(name+'.olean')),name+'.lean'],name+'-log.txt')
if opt.browser:
    import math,cmath
    from playwright.sync_api import sync_playwright
    def reference(R,p,o,j,m):
        A=64*R
        d=math.sqrt(math.pi*A/1.5)
        h=(R-2*d)*p/100
        energies=[math.sqrt(A*A+2*A*(h+l*d)) for l in range(3)]
        dt=j*math.pi/(200*(energies[1]-energies[0]))
        def read(t):
            if m=='root':
                phases=[0,energies[1]-energies[0],energies[1]-energies[0],energies[2]-energies[0]]
            elif m=='extra':
                phases=[0,0,0,-math.pi/1.5]
            else:
                rate=d/math.sqrt(1+2*(h+d)/A)
                phases=[0,rate,rate,2*rate]
            v=[.5*cmath.exp(-1j*t*u) for u in phases]
            return 2*(v[0].conjugate()*v[1]-v[2].conjugate()*v[3])
        return (read(1.5+o/10000+dt)+read(1.5+o/10000-dt))/2
    with sync_playwright() as pl:
        browser=pl.chromium.launch(executable_path=opt.browser,headless=True)
        for width in (320,390,768,1200):
            page=browser.new_page(viewport={'width':width,'height':890})
            errors=[]
            page.on('pageerror',lambda e:errors.append(str(e)))
            page.goto((root/'index.html').as_uri())
            for f in page.locator('a').evaluate_all("links=>links.map(x=>x.getAttribute('href'))"):
                assert (root/f).is_file() and (root/f).resolve().is_relative_to(root)
            def read():
                assert page.evaluate('document.documentElement.scrollWidth')<=width
                return float(page.inner_text('#length'))
            assert read()>.99
            for button,low,high in [('offsetOnly',.99,1),('erase',0,.01),('reset',.99,1),('mean',0,0),('extra',1,1),('root',.99,1)]:
                page.click('#'+button)
                assert low<=read()<=high
            rows=page.evaluate("""()=>{
                const rows=[];
                for (const m of ['mean','extra','root']) for(const r of [600,3000,1000000])
                for(const p of [0,30,100]) for(const o of [-100,0,100])
                for(const j of [0,50,100]){
                    mode=m;
                    for (const [id,v] of Object.entries({range:r,sector:p,offset:o,noise:j})) el(id).value=v;
                    render();
                    rows.push([r,p,o,j,m,...['x','y','length'].map(k=>Number(el(k).textContent.split(' = ').pop()))]);
                }
                return rows;
            }""")
            assert len(rows)==243
            for r,p,o,j,m,x,y,length in rows:
                ans=reference(r,p,o,j,m)
                assert max(abs(x-ans.real),abs(y-ans.imag),abs(length-abs(ans)))<6e-7
            read()
            assert not errors,errors
            page.close()
        browser.close()
    print('243 settings at each of four widths matched a four-amplitude calculation. PASS.')
print('PASS')
