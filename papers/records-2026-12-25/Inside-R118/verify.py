"""R118 offline replay. No access to earlier working directories is needed."""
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
lean_report('Bridge','BO118',12)
lean_report('Access/Access','Aperture',4)
lean_report('Rates/Decision','ClockEight',3)
lean_report('Rates/Retention','Retention',5)
print(len(expected.splitlines()),'files matched. 24 saved dependency reports. Local Markdown links checked.',flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('Access/check','Access/cross','Access/records','Rates/check','Rates/rotate',
                 'Rates/copies','Rates/optimize','Rates/decision','Information/check',
                 'Collision/check','Transport/check','Rates/joint','Gate/check'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')
if opt.lean:
    for name in ('Bridge','Access/Access','Rates/Decision','Rates/Retention'):
        run(['lean','-j4','-DwarningAsError=true',name+'.lean'],name+'-log.txt')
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
            def links(here):
                for f in page.locator('a').evaluate_all("links=>links.map(x=>x.getAttribute('href'))"):
                    dest=(here/f).resolve()
                    assert dest.is_file() and dest.is_relative_to(root)
            links(root)
            assert value('two')=='0.5403%' and '554 independent' in value('outcome')
            assert value('one')=='2.4472%' and '93.30%' in value('detail')
            page.click('#contact')
            assert 'already happened' in value('detail')
            links(root)
            for t in ['-12','0','12']:
                page.locator('#arrival').fill(t)
                ok()
            page.click('#timed')
            page.locator('#arrival').fill('3')
            assert 'Both point' in value('detail')
            page.locator('#arrival').fill('-4')
            assert '93.30%' in value('detail')
            for n in ('0','13','5'):
                page.locator('#energy').fill(n)
                ok()
            for panel in page.locator('summary').all():panel.click()
            page.click('#reset')
            assert value('levels')=='9 levels' and '93.30%' in value('detail')
            ok()
            if w==1200:
                assert page.evaluate("""()=>{
                    if(data.length!=14)return false
                    for(let k=0;k<data.length;k++){
                       $('energy').value=k;clock()
                       let {m,r,p,j}=data[k],J=0,z=0
                       if(r.length!==m+1||Math.abs(r.reduce((a,b)=>a+b,0)-1)>1e-12)return false
                       if($('chart').querySelectorAll('rect').length!==2*(m+1))return false
                       for(let n=0;n<=m+2;n++){
                           const a=r[n]||0,b=r[n-1]||0,c=r[n-2]||0
                           const v=(a+2*b+c)/4,h=(a-2*b+c)/4
                           const g=Math.sqrt(Math.max(0,v*v-h*h))
                           J+=g;z+=Math.sqrt(v*(v+g)/2)
                       }
                       if(Math.abs((1-J)/2-p)>1e-12||Math.abs((1-z*z)-j)>1e-12)return false
                    }
                    return true
                }""")
            page.close()
        browser.close()
        print('Four widths, two triggers, 14 clock distributions, both error formulas and links passed.')
print('PASS')
