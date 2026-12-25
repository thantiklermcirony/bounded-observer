"""R166 offline replay. Lean mode requires the pinned One Law environment."""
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
lean_report('Parts', 'Parts', 8)
lean_report('Turns', 'Turns', 8)
lean_report('Cuts', 'Cuts', 8)
lean_report('Source', 'Source', 8)
lean_report('FromReturns', 'FromReturns', 4)
lean_report('Orientation', 'Orientation', 10)
print(len(expected.splitlines()),"files matched. 46 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('turns', 'bright', 'depth', 'source', 'noise', 'visible', 'calibration', 'leakage', 'exchange', 'passive'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled166-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in ('Parts','Turns','Cuts','Source','FromReturns','Orientation'):
            run(['lean','-j4','-DwarningAsError=true','-o',str(Path(tmp)/(name+'.olean')),name+'.lean'],name+'-log.txt')
if opt.browser:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pl:
        browser=pl.chromium.launch(executable_path=opt.browser,headless=True)
        for w in (320,390,768,1200):
            page=browser.new_page(viewport={'width':w,'height':970},device_scale_factor=.75)
            errs=[]
            page.on('pageerror',lambda e:errs.append(str(e)))
            page.goto((root/'turns.html').as_uri())
            def value(name):return page.locator('#'+name).text_content()
            def ok():
                assert not errs,errs
                assert page.evaluate('document.documentElement.scrollWidth')<=w
            ok()

            import turns
            rows=page.evaluate('''() => Array.from({length:91},(_,i)=>{
              const slider=document.getElementById("theta");
              slider.value=i;slider.dispatchEvent(new Event("input"));
              return ["bare","direct","echo"].map(key=>Number(document.getElementById(key+"P").dataset.probability));
            })''')
            for i,row in enumerate(rows):
                turns.eq(row,turns.probe(i))
            for key,angle,expected in [('commute',0,'0%'),('middle',45,'25%'),('oppose',90,'100%')]:
                page.click('#'+key)
                assert int(page.input_value('#theta'))==angle and value('directP')==expected
                ok()
            page.locator('#theta').fill('30')
            assert [value(x+'P') for x in ('bare','direct','echo')]==['25%','6.25%','56.25%']
            for key,word,out in [('clear','I','100%'),('addX','X','0%'),('addY','XY','0%'),
                                 ('undo','X','0%'),('reset','XYXY','100%')]:
                page.click('#'+key)
                assert value('word')==word and value('return0')==value('return90')==out
                ok()
            page.click('#math summary')
            ok()
            page.close()
        browser.close()
        print('All 91 angles vs direct matrices, endpoint challenge and controls at four widths. PASS.')
print('PASS')
