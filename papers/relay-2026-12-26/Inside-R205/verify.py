"""R205 offline replay. Lean mode requires the pinned Mathlib environment."""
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
lean_report('Rank','RankTest',9)
lean_report('Readings','Readings',4)
lean_report('Copies','Copies',5)
lean_report('Average','FrameAverage',6)
lean_report('Phase','Phase',6)
print(len(expected.splitlines()),"files matched. 30 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('frames','spin','rotations','modes','scatter','phase'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled205-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in ('Rank','Readings','Copies','Average','Phase'):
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
            from fractions import Fraction as F
            import math
            total=0
            for mode in (0,1,2):
                page.locator('[data-id="'+str(mode)+'"]').click()
                assert page.locator('[aria-pressed=true]').count()==1
                assert page.locator('#gap').is_disabled()==(mode!=2)
                assert page.locator('#couple').is_disabled()==(mode==0)
                assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
                rows=page.evaluate("""()=>{
                    const rows=[];
                    for(let g=1;g<=(mode===2?14:1);g++){
                      el('gap').value=g;
                      for(let b=0;b<=(mode?10:0);b++){
                        el('couple').value=b;
                        for(let k=0;k<=24;k++){
                          el('error').value=k;
                          el('error').dispatchEvent(new Event('input'));
                          rows.push([Number(el('gapt').textContent),Number(el('couplet').textContent),
                            Number(el('errort').textContent),Number(el('signal').textContent),
                            el('count').textContent.includes('two'),el('finding').textContent.includes('disjoint'),
                            el('mass').textContent.split('±')[1]||'']);
                        }
                      }
                    }
                    return rows
                }""")
                i=0
                for g in (range(1,15) if mode==2 else [0]):
                    for b in (range(11) if mode else [0]):
                        for k in range(25):
                            gap,coupling,err,signal,two,split,shown=rows[i]
                            i+=1
                            s=F(b*b,400)
                            e=F(k,4000)
                            w=F(g,100)
                            assert (gap,coupling,err,signal)==(float(w),b/10,float(e),float(s))
                            assert two==(s>2*e)
                            assert split==(two and w>9*e/s)
                            if two:
                                radius=float(9*e/(2*s))
                                assert -1e-12<=float(shown.rstrip('.'))-radius<=.0001000001
                            else:assert not shown
                assert len(rows)==i
                total+=i
                assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
            assert total==4150
            points=page.evaluate("""()=>Array.from({length:41},(_,i)=>{
                el('rap').value=i+40;
                el('rap').dispatchEvent(new Event('input'));
                return [Number(el('rapt').textContent),Number(el('dot').getAttribute('cx')),
                  Number(el('dot').getAttribute('cy')),
                  ...Array.from(document.querySelectorAll('#bars .track span'),x=>parseFloat(x.style.height)/100)]
            })""")
            for k,(r,x,y,p,q,u,v) in enumerate(points):
                assert r==(k+40)/100
                t=math.sinh(r)
                target=(t-1j)/(t+1j)
                assert abs(complex((x-71)/60,(71-y)/60)-target)<1e-10
                assert abs(complex(p-q,u-v)-target)<2e-5
                assert abs(p+q-1)+abs(u+v-1)<2e-5
            assert not errors,errors
            page.close()
            print('Width',width,'checked',total,'mode examples and 41 collision phases.',flush=True)
        browser.close()
print('R205 replay complete.')
