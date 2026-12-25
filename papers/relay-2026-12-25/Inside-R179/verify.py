"""R179 offline replay. Lean mode requires the pinned Mathlib environment."""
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
lean_report('ReturnLaw','ReturnLaw',17)
print(len(expected.splitlines()),"files matched. 17 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('legendre','spectrum','exchange','purity','resonance','pairing','gravity'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled179-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in ('ReturnLaw',):
            run(['lean','-j4','-DwarningAsError=true','-o',str(Path(tmp)/(name+'.olean')),name+'.lean'],name+'-log.txt')
if opt.browser:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pl:
        browser=pl.chromium.launch(executable_path=opt.browser,headless=True)
        for width in (320,390,768,1200):
            page=browser.new_page(viewport={'width':width,'height':970},device_scale_factor=.75)
            errs=[]
            page.on('pageerror',lambda e:errs.append(str(e)))
            page.goto((root/'index.html').as_uri())
            def value(name):return page.locator('#'+name).text_content()
            def ok():
                assert not errs,errs
                assert page.evaluate('document.documentElement.scrollWidth')<=width
            ok()

            for f in page.locator('a').evaluate_all("links=>links.map(x=>x.getAttribute('href'))"):
                assert (root/f).is_file() and (root/f).resolve().is_relative_to(root)

            from math import sqrt,cos,pi,prod
            assert value('gap')=='0.14440'
            page.click('#coincide')
            assert value('gap')=='0.00000'
            page.click('#apart')
            page.press('#filter','ArrowRight')
            assert value('strength')=='9'
            page.press('#delay','ArrowRight')
            assert value('dt')=='0.51'
            page.click('#second')
            ok()
            assert value('gap')=='0.99950'
            page.click('#move')
            assert 'Outside' in value('msg')
            page.click('#cert')
            assert 'Within' in value('msg')
            page.press('#elapsed','ArrowRight')
            assert value('et')=='641.77'
            b_list=[[1/16,1/8,1/32],[1/8,1/32,1/16]]
            k=[.5,1,2]
            for m,B in zip(['A','B'],b_list):
                ys=page.locator('#map'+m+' line').evaluate_all("lines=>lines.map(l=>[+l.getAttribute('y1'),+l.getAttribute('y2')])")
                assert len(ys)==6
                for i,b in enumerate(B):
                    mid=[1/8,1/16,1/32].index(b)
                    end=[1/8,1/16,1/32].index(k[i]*b)
                    assert ys[2*i]==[57+40*i,57+40*mid] and ys[2*i+1]==[57+40*mid,57+40*end]
            rows=page.evaluate("""()=>{
             const out=[];
             function row(time,z){
               draw();out.push([second,time,z, ...['A','B','gap'].map(id=>+el(id).textContent),
                el('msg').classList.contains('warn'),
                ...Array.from(el('curve').querySelectorAll('circle'),c=>+c.getAttribute('cy'))]);
             }
             selectMode(false);
             for(let z of [1,3,8,14,21,32])for(let i=0;i<=200;i+=5){
               el('delay').value=i;el('filter').value=z;row(i/100,z);
             }
             selectMode(true);
             for(let i of [...Array.from({length:101},(_,j)=>63300+10*j),64165,64166,64176,64186,64187]){
               el('elapsed').value=i;row(i/100,0)
             }
             return out;
            }""")
            assert len(rows)==352
            for mode,t,z,a,b,gap,warn,y1,y2 in rows:
                vals=[]
                for B in b_list:
                    if mode:
                        e=sum(3*sqrt(2)*v/8*(1-1/sqrt(1+4*w)) for v,w in zip(k,B))
                        vals.append((1+cos(t*e))/2)
                    else:
                        f=1.
                        for v,coupling in zip(k,B):
                            r=(1+1/(z*v*coupling))**(-2)
                            f*=(1+r*r-2*r*cos(2*pi*v*t))/(1-r)**2
                        vals.append(f**(-.25))
                assert warn==(mode and not 641.66<=t<=641.86)
                for u,v in zip([a,b,gap],vals+[abs(vals[0]-vals[1])]):
                    assert abs(u-v)<.0000051
                assert all(abs(y-213+187*u)<1e-8 for u,y in zip(vals,[y1,y2]))
            page.click('#first')
            ok()
            page.close()
        browser.close()
        print('352 chart cases, assignment lines, timing window and controls at each of four widths. PASS.')
print('PASS')
