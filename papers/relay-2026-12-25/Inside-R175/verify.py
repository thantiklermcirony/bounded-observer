"""R175 offline replay. Lean mode requires the pinned Mathlib environment."""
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
lean_report('Transverse', 'Transverse', 3)
lean_report('Curvature', 'Curvature', 5)
lean_report('LocalRate', 'LocalRate', 4)
lean_report('Feedback', 'Feedback', 7)
lean_report('Match', 'Match', 6)
print(len(expected.splitlines()),"files matched. 25 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('planes', 'data', 'local', 'freedom', 'curl', 'feedback'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled175-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in ('Transverse','Curvature','LocalRate','Feedback','Match'):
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
              const rows=[], el=k=>document.getElementById(k);
              const vals=[...Array.from({length:201},(_,i)=>[i-100,73,160]),
                          ...Array.from({length:201},(_,i)=>[-66,i,120]),
                          ...Array.from({length:401},(_,i)=>[66,133,i-200])];
              for(const i of [-100,0,100])for(const j of [0,100,200])for(const k of [-200,0,200])vals.push([i,j,k]);
              for(let [i,j,k] of vals){
                el('power').value=i;el('tilt').value=j;el('bend').value=k;
                el('power').dispatchEvent(new Event('input'));
                const sample=id=>el(id).getAttribute('d').slice(1).split("L").filter((v,a)=>a%40===0)
                   .map(point=>point.split(" ").map(Number));
                rows.push([i,j,k,...JSON.parse(el('graph').dataset.values),el('truth').textContent,el('seen').textContent,
                  document.documentElement.scrollWidth,+el('wc').getAttribute('cy'),+el('jc').getAttribute('cy'),
                  sample('flow'),sample('current')]);
              }
              return rows;
            }''')
            assert len(rows)==830
            for i,j,k,J,W,d,a,c,width,wc,jc,wpts,jpts in rows:
                assert width<=w and len(wpts)==len(jpts)==5
                p,h,b=i/100,j/100,k/100
                speed=(1+h*h)**.5
                assert abs(J-1/speed**2)<1e-12 and abs(W-speed**(2*p-2))<1e-12
                assert abs(d-2*b*h*(p-1)/speed**4)<1e-12
                assert abs(float(a)-J)<=.00005001 and abs(float(c)-d)<=.00005001
                assert abs(jc+89*J-197)<1e-11 and abs(wc+89*W-197)<1e-11
                for r in range(5):
                    z=(r-2)/8
                    s=(1+(h+b*z)**2)**.5
                    for (x,y),ref in [(wpts[r],s**(2*p-2)),(jpts[r],1/s**2)]:
                        assert abs(x-296-968*z)<1e-12 and abs(y+89*ref-197)<1e-10
            for button,res in [('unit','-1.0000'),('flat','-0.5000'),('hide','0.0000')]:
                page.click('#'+button)
                assert value('truth')=='0.5000' and value('seen')==res
            page.press('#power','ArrowLeft')
            assert value('p')=='0.99' and value('seen')=='-0.0050'
            page.press('#tilt','ArrowRight')
            assert value('h')=='1.01'
            page.press('#bend','ArrowLeft')
            assert value('b')=='0.99'
            ok()
            page.close()
        browser.close()
        print('830 settings, profiles, readouts, presets and keyboard at each of four widths. PASS.')
print('PASS')
