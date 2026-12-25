"""R178 offline replay. Lean mode requires the pinned Mathlib environment."""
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
lean_report('PulseLaw','PulseLaw',22)
print(len(expected.splitlines()),"files matched. 22 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('short','pulse','scan','blind','expansion','scattering','drive','budget','meter'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled178-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in ('PulseLaw',):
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

            from math import sin,sqrt,pi
            assert value('ratio')=='1.32326' and 'excluded' in value('decision')
            page.click('#fake')
            assert value('ratio')=='1.32658' and 'false positive' in value('decision')
            ok()
            page.click('#short')
            assert value('ratio')=='1.00000' and 'Inconclusive' in value('decision')
            page.press('#duration','ArrowRight')
            assert value('time')=='0.005'
            page.click('#reset')
            rows=page.evaluate("""()=>{
              let results=[];
              for(const m of ['one','pair','fast'])for(let d=1;d<=110;d++){
                showWork(m,d);
                results.push([m,d,+el('ratio').textContent,+el('angle').textContent,
                    el('decision').classList.contains('warn'),
                    ...Array.from(el('plot').querySelectorAll('circle'),p=>+p.getAttribute('cy'))]);
              }
              return results;
            }""")
            models={'pair':[(1/8,2),(32,1)],'one':[(1,1),(1,2)],'fast':[(1,48)]}
            for m,d,t,angle,bad,*pos in rows:
                ys=[]
                z=0
                for q in (1/32,257/64,8):
                    E=0
                    for b,k in models[m]:
                        x=k*d/1000/sqrt(1+b*q)
                        z=max(z,x)
                        E+=k/sqrt(1+b)*(q-1)**2*b*b*sin(x)**2/(4*(1+b)*(1+b*q))
                    ys.append(d/1000*abs(q-1)/sqrt(4*E))
                assert abs(t-2*ys[1]/(ys[0]+ys[2]))<.0000051
                assert abs(angle-z)<.0000051 and bad==(z>.2)
                assert len(pos)==3 and all(abs(y-225+h/(1.18*max(ys))*191)<1e-8 for h,y in zip(ys,pos))
            page.click('#echoTab')
            assert value('one')=='1.000000' and value('two')=='0.518896'
            ok()
            page.click('#same')
            assert value('one')==value('two')=='1.000000'
            page.click('#revive')
            page.press('#pulse','ArrowRight')
            assert value('tread')=='2.01π'
            data=page.evaluate("""()=>{
              let data=[];
              for(let r of [1,3,9,36])for(let p=0;p<=400;p+=25)for(let u of [0,50,100,177,200]){
                el('base').value=r;el('pulse').value=p;el('delay').value=u;echo();
                data.push([r,p,u,...['one','two','clock'].map(k=>+el(k).textContent),
                     ...Array.from(el('curve').querySelectorAll('circle'),c=>+c.getAttribute('cy'))]);
              }
              return data;
            }""")
            for r,p,u,x,y,clock,a,c in data:
                s=7/9 if r==9 else 1/r
                t=p*pi/100
                D=u*pi*sqrt(5)/400
                assert abs(clock-t-sqrt(s)*D)<.0000051
                for spectrum,v,cy in [([3],x,a),([9,3/7],y,c)]:
                    pol=1
                    for b in spectrum:
                        ratio=sqrt((1+b*s)/(1+b))
                        nu=((ratio-1/ratio)*sin(t/sqrt(1+b)))**2/4
                        pol*=1+4*nu*(1+nu)*sin(D/sqrt(1+b*s))**2
                    assert abs(pol**(-.25)-v)<.00000051
                    assert abs(cy-208+174*pol**(-.25))<1e-8
            page.select_option('#base','1')
            assert value('one')==value('two')=='1.000000'
            page.click('#workTab')
            ok()
            page.close()
        browser.close()
        print('330 work and 340 echo cases, markers and controls at each of four widths. PASS.')
print('PASS')
