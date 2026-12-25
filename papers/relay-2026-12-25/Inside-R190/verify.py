"""R190 offline replay. Lean mode requires the pinned Mathlib environment."""
import argparse,hashlib,os,re,subprocess as sp,sys
from pathlib import Path
root=Path(__file__).resolve().parent
args=argparse.ArgumentParser()
args.add_argument('--portable',action='store_true')
args.add_argument('--lean',action='store_true')
args.add_argument('--browser')
args.add_argument('--fetch',action='store_true')
opt=args.parse_args()
if not __debug__ or opt.portable and (opt.lean or opt.browser or opt.fetch):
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
lean_report('TwoViews','TwoViews',25)
print(len(expected.splitlines()),"files matched. 25 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('four','recover','geometry','density','work','source','data'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.fetch:
    run([sys.executable,'-B','data.py','--fetch'],'data-full.txt')
if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled190-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in ('TwoViews',):
            run(['lean','-j4','-DwarningAsError=true','-o',str(Path(tmp)/(name+'.olean')),name+'.lean'],name+'-log.txt')
if opt.browser:
    import math
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        browser=p.chromium.launch(executable_path=str(Path(opt.browser).resolve()),headless=True)
        for width in (320,390,810,1280):
            page=browser.new_page(viewport={'width':width,'height':900})
            errors=[]
            page.on('pageerror',lambda e:errors.append(str(e)))
            page.goto((root/'index.html').as_uri())
            for link in page.locator('a').all():
                assert (root/link.get_attribute('href')).is_file()
            for i in ('same','second','contrast'):
                page.locator('#'+i).click()
                if i=='same':assert page.locator('#prob1').inner_text()=='50.00000%'
                if i=='contrast':assert page.locator('#prob0').inner_text()=='0.00175%'
            for d in page.locator('details summary').all():d.click()
            rows=page.evaluate("""() => {
              let rows=[];
              for(let i=0;i<=80;i++)for(const v of [0,9,51,75,100]){
                el('angle').value=i/2;el('angle').dispatchEvent(new Event('input'));
                el('fixture').value=v;el('fixture').dispatchEvent(new Event('input'));
                if(document.documentElement.scrollWidth>window.innerWidth)throw Error('overflow');
                rows.push([i,v,...['prob0','prob1','overlap','err'].map(id=>parseFloat(el(id).textContent)),el('energy').textContent]);
              }
              return rows;
            }""")
            assert len(rows)==405 and not errors,errors
            for i,v,left,right,overlap,err,energies in rows:
                theta=math.radians(i/2)
                c,s=math.cos(theta),math.sin(theta)
                a,b=c*c-s*s,2*c*s
                assert abs(left-50*(a-b)**2)<1e-5,(i,v,left,right,err)
                assert abs(right-50*(a+b)**2)<1e-5
                assert abs(overlap-5/6)<1e-6 and err<5e-8 and energies=="1.250 / 5.000"
            page.close()
        browser.close()
    print('405 scan fits per width agree with independently propagated states at four widths.')
print('PASS')
