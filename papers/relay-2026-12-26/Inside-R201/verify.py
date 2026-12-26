"""R201 offline replay. Lean mode requires the pinned Mathlib environment."""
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
lean_report('ReturnTest','ReturnTest',9)
lean_report('Buried','Buried',3)
lean_report('Average','Average',9)
lean_report('Network','Network',5)
print(len(expected.splitlines()),"files matched. 26 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('returns','finite','buried','threshold','offsets','interference'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled201-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in ('ReturnTest','Buried','Average','Network'):
            run(['lean','-j4','-DwarningAsError=true','-o',str(Path(tmp)/(name+'.olean')),name+'.lean'],name+'-log.txt')


if opt.browser:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pl:
        browser=pl.chromium.launch(executable_path=str(Path(opt.browser).resolve()),headless=True)
        for width in (320,390,800,1280):
            page=browser.new_page(viewport={'width':width,'height':920})
            errors=[]
            page.on('pageerror',lambda e:errors.append(str(e)))
            page.goto((root/'index.html').as_uri())
            for link in page.locator('a').all():
                assert (root/link.get_attribute('href')).is_file()
            import cmath,math
            rows=[]
            for mode in ('plus','ordinary','minus','end'):
                page.locator('[data-mode="'+mode+'"]').click()
                assert page.locator('[aria-pressed=true]').count()==1
                assert page.locator('#bias').is_disabled()==(mode=='end')
                assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
                assert page.evaluate("document.getElementById('plot').getBBox().y>=0")
                assert page.evaluate('render()[0]')==dict(plus=.5,ordinary=0,minus=-.5,end=1)[mode]
                if mode in ('minus','end'):
                    rows+=page.evaluate("""lim => {
                      const out=[];
                      for(let j=lim?100:-99;j<=(lim?100:99);j++){
                        if(!lim) el("bias").value=j;
                        for(let k=0;k<=100;k+=10){
                          el('path').value=k; el("path").dispatchEvent(new Event("input"));
                          out.push([j,k,...render(),...['ratio','ei','pi'].map(id=>Number(el(id).textContent))]);
                        }
                      }
                      return out
                    }""",mode=='end')
            assert len(rows)==2200
            for j,k,b,t,e0,p0,E,p,r,x,y,z in rows:
                assert b==j/100 and t==k/100
                def pair(f):
                    if b==1:
                        a=math.log(1.5*math.pi)/2+.75j*math.pi*f
                        c=cmath.exp(2*a)
                        return ((1+c)/2-a).imag,((1-c)/2-a).imag
                    a=1j*math.pi*f
                    l,h=cmath.exp((b+1)*a),cmath.exp((b-1)*a)
                    return ((h+l)/2).imag,((h-l)/2).imag
                a,d=pair(1)
                assert max(abs(x1-x2) for x1,x2 in zip((e0,p0,E,p,r),(*pair(t),a,d,math.exp(a))))<1e-12
                assert max(abs(x-math.exp(a)),abs(y-a),abs(z-d))<5.01e-7
            assert not errors,errors
            page.close()
            print('Screen',width,'checked all 200 laws at 11 path positions and 4 presets.',flush=True)
        browser.close()
print('R201 replay complete.')
