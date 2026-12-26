"""R192 offline replay. Lean mode requires the pinned Mathlib environment."""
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
lean_report('SignedSource','SignedSource',12)
lean_report('CurrentLaw','CurrentLaw',9)
lean_report('PositivePort','PositivePort',7)
lean_report('Reversal','Reversal',8)
lean_report('Frame','Frame',9)
lean_report('UnknownFrame','UnknownFrame',17)
print(len(expected.splitlines()),"files matched. 62 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('alternatives', 'components', 'current', 'frameerrors', 'frames', 'gravity', 'joint', 'material', 'moments', 'purity', 'quiet', 'resolution', 'signed', 'spectrum', 'unknown'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled192-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in ('SignedSource', 'CurrentLaw', 'PositivePort', 'Reversal', 'Frame', 'UnknownFrame'):
            run(['lean','-j4','-DwarningAsError=true','-o',str(Path(tmp)/(name+'.olean')),name+'.lean'],name+'-log.txt')

if opt.browser:
    from playwright.sync_api import sync_playwright
    import numpy as np
    with sync_playwright() as p:
        browser=p.chromium.launch(executable_path=str(Path(opt.browser).resolve()),headless=True)
        for width in (320,390,800,1280):
            page=browser.new_page(viewport={'width':width,'height':900})
            errors=[]
            page.on('pageerror',lambda e:errors.append(str(e)))
            page.goto((root/'index.html').as_uri())
            for link in page.locator('a').all():
                assert (root/link.get_attribute('href')).is_file()
            for i,x in enumerate([0,4,4,4,-4]):
                page.locator('[data-i="'+str(i)+'"]').click()
                assert page.locator('[aria-pressed=true]').count()==1
                assert page.locator('[data-i="'+str(i)+'"]').get_attribute('aria-pressed')=='true'
                assert page.locator('#plot path').count()>=6
                dirac,rival=[np.linalg.eigvalsh(H)[1] for H in (
                    [[3,x],[x,-3]],[[3,x*np.sqrt(.8)],[x*np.sqrt(.8),-2.04+.16*x]])]
                for name,expect in zip(['dirac','rival','gap'],[dirac,rival,abs(dirac-rival)]):
                    assert abs(float(page.locator('#'+name).inner_text())-expect)<.0000051
                assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
            data=page.evaluate("""() => {
              let result=[];
              for(let j=0;j<=95;j++) {
                const s=document.querySelector('#speed');
                s.value=j; s.dispatchEvent(new Event('input'));
                result.push(Number(document.querySelector('#floor').textContent));
                if(document.documentElement.scrollWidth>innerWidth)throw Error("overflow");
              }
              return result;
            }""")
            assert not errors and len(data)==96,errors
            for j,reading in enumerate(data):
                assert abs(reading-np.sinh(np.arctanh(j/100)))<.0000501
            page.close()
        browser.close()
    print('Five momentum settings and 96 frame speeds verified at each of four widths.')
print('PASS')
