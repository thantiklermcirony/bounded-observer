"""R210 offline replay. Lean mode requires the pinned Mathlib environment."""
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
reports={'Barrier':7,'Budget':11,'Locality':9,'Shell':5,'Transfer':3}
for name,count in reports.items():lean_report(name,name+'210',count)
assert sum(reports.values())==35
print(len(expected.splitlines()),"files matched. 35 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('device','lattice','locality','pair','shell','stress','transfer'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled210-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in reports:
            run(['lean','-j4','-DwarningAsError=true','-o',str(Path(tmp)/(name+'.olean')),name+'.lean'],name+'-log.txt')


if opt.browser:
    from playwright.sync_api import sync_playwright
    import csv,math,itertools
    def data(file,action,n):
        with (root/file).open(encoding='ascii') as fp:
            rs=[a for a in csv.DictReader(fp) if a['action']==action]
        return [[float(rs[i]['aE']),float(rs[i]['aE_error']),.5*10**(-len(rs[i]['aE'].split('.')[1]))]for i in n]
    inputs=[data('Table6.csv',a,[0,1,2,4,5])+data('Transfer.csv',a,[0,1,2]) for a in ['KS','Naik']]
    def limits(a,r,j):
        rows=[inputs[a][i] for i in (0,1+r,3+r,5,6+r)]
        def evaluate(sign):
            m,e,d,h,v=[x+z*(j*b+c) for (x,b,c),z in zip(rows,sign)]
            u=(d*d-4*e*e+3*m*m)/(4*(d-2*e))
            assert e>u and h>m and d/2>u
            return u+math.sqrt(h*h+(e-u)**2-m*m),v
        x,y=zip(*(evaluate(z) for z in itertools.product([-1,1],repeat=5)))
        cx,cy=evaluate([0]*5)
        return [min(x),cx,max(x),min(y),cy,max(y)]
    from scipy.optimize import brentq
    def cost(B,p,R):
        t=math.pi/(2*B)
        a=2*R+t
        c=math.log(2/(p*math.sin(t)))
        y=brentq(lambda u:B*math.atan(u/a)-(B*u+c)*a/(a*a+u*u),0,1000)
        return -(math.log(2)+(B*y+c)*math.pi/(2*math.atan(y/a)))/math.log(10.)
    with sync_playwright() as pl:
        browser=pl.chromium.launch(executable_path=str(Path(opt.browser).resolve()),headless=True)
        for width in (320,390,800,1280):
            page=browser.new_page(viewport={'width':width,'height':920})
            errors=[]
            page.on('pageerror',lambda e:errors.append(str(e)))
            page.goto((root/'index.html').as_uri())
            for link in page.locator('a').all():
                assert (root/link.get_attribute('href')).is_file()
            assert page.evaluate('inputs')==inputs
            assert page.evaluate("document.documentElement.scrollWidth<=window.innerWidth")
            assert 'Separated' in page.locator('#verdict').inner_text()
            page.locator('[data-action="1"]').click()
            assert 'overlap' in page.locator('#verdict').inner_text()
            page.locator('[data-ray="0"]').click()
            assert page.locator('#which').inner_text()=='Naik · 001'
            q,z=page.evaluate("""()=>{
              const q=[],z=[];
              for(let a=0;a<2;a++)for(let r=0;r<2;r++)for(let j=0;j<=80;j++){
                 action=a;ray=r;el('err').value=j/20;el('err').dispatchEvent(new Event('input'));
                 q.push([a,r,j/20,test(a,r,j/20),el('verdict').textContent.includes('Separated'),+el('predLo').textContent,+el('obsHi').textContent]);
              }
              for(let B=1;B<=4;B+=.5)for(let j=1;j<=19;j+=2)for(let i=1;i<=80;i+=4){
                 const p=j/20,R=i/20;
                 z.push([B,p,R,bound(B,p,R)]);
              }
              el('cap').value=4;el('radius').value=4;el('prob').value=5;
              el('cap').dispatchEvent(new Event('input'));
              return [q,z];
            }""")
            assert len(q)==324 and len(z)==1400
            for a,r,j,h,fail,y1,y2 in q:
                expected=limits(a,r,j)
                assert max(abs(w-v) for w,v in zip(h,expected))<1e-11
                assert abs(y1-h[0])<5.01e-6 and abs(y2-h[-1])<5.01e-6
                assert fail==(expected[0]>expected[-1]) and expected[3]<expected[2]
            for B,p,R,value in z:
                assert abs(cost(B,p,R)-value)<1e-10
            assert '−' in page.locator('#limit').inner_text()
            assert page.evaluate("document.documentElement.scrollWidth<=window.innerWidth")
            assert not errors,errors
            page.close()
            print(width,'px matched. Controls, 324 interval tests (32 corners), 1400 localization bounds.',flush=True)
        browser.close()
print('R210 replay complete.')
