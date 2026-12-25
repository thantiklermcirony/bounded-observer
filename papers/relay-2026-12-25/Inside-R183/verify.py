"""R183 offline replay. Lean mode requires the pinned Mathlib environment."""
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
lean_report('RelativeTick','RelativeTick',13)
print(len(expected.splitlines()),"files matched. 13 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('relative','product','coherence'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled183-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in ('RelativeTick',):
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

            assert value('prob')=='0%' and value('tick')=='7'
            page.click('#next')
            assert value('prob')=='100%' and value('offset')=='8'
            page.click('#common')
            assert value('offset')=='0' and value('prob')=='0%'
            page.click('#erase')
            assert value('prob')=='22.2%' and value('weight').startswith('1/81')
            page.click('#reset')
            assert value('tick')=='7' and value('offset')=='7'
            page.click('#last')
            assert value('tick')=='8'
            ok()
            records = page.evaluate("""()=>{
                const out=[];
                for(const mode of modes){
                    choose(mode);
                    for(let j=0;j<=9;j++){
                        el('step').value=j;render();
                        out.push([mode,j,el('prob').textContent,el('offset').textContent,
                                  [...el('face').querySelectorAll('rect')].map(r=>r.getAttribute('fill'))]);
                    }
                }
                return out;
            }""")
            assert len(records)==30
            for mode,j,p,offset,colors in records:
                k=0 if mode=='common' else j%9
                erase=mode=='erase'
                assert p==('22.2%' if erase and k else '100%' if not erase and k==8 else '0%')
                assert offset==('Unknown' if erase else str(k))
                assert len(colors)==81
                for i,col in enumerate(colors):
                    a,r=divmod(i,9)
                    assert col==('#498c88' if erase else '#81decb' if (a-r)%9==k else '#21464e')
            for n,bias,label,ch in [(40,'0','zero','4.50%'),(40,'0.01','Too few','5% threshold'),
                                  (100,'0','2 losses','1.77%'),(100,'0.01','2 losses','3.96%'),
                                  (200,'0','8 losses','3.38%'),(200,'0.01','6 losses','2.36%')]:
                page.select_option('#trials',str(n))
                page.select_option('#bias',bias)
                assert label in value('rule') and ch in value('chance'),(n,bias,value('rule'),value('chance'))
                ok()
            page.close()
        browser.close()
        print('30 clock states, their 81 cells and six test plans at each of four widths. PASS.')
print('PASS')
