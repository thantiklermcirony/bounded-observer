"""R132 offline replay. No access to earlier working directories is needed."""
import argparse,hashlib,os,re,subprocess as sp,sys
from pathlib import Path
root=Path(__file__).resolve().parent
args=argparse.ArgumentParser()
args.add_argument('--portable',action='store_true')
args.add_argument('--lean',action='store_true')
args.add_argument('--browser')
args.add_argument('--archive',nargs=2,metavar=('LAB','CACHE'))
opt=args.parse_args()
if not __debug__ or opt.portable and (opt.lean or opt.browser or opt.archive):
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
lean_report('Reach/Reach', 'Reach', 9)
lean_report('Record/Record', 'Record', 14)
lean_report('Dispersion/Dispersion', 'Dispersion', 17)
lean_report('Mixture/Mixture', 'Mixture', 18)
lean_report('Radiation/Radiation', 'Radiation', 12)
print(len(expected.splitlines()),"files matched. 70 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('Reach/check', 'Record/check', 'Dispersion/check', 'Mixture/check', 'Radiation/check', 'Record/supply'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')
if opt.lean:
    for name in ('Reach/Reach', 'Record/Record', 'Dispersion/Dispersion', 'Mixture/Mixture', 'Radiation/Radiation'):
        run(['lean','-j4','-DwarningAsError=true',name+'.lean'],name+'-log.txt')

if opt.archive:
    lab,cache=[str(Path(x).resolve()) for x in opt.archive]
    for stem in ['Reach/audit','Reach/pairs']:
        run([sys.executable,'-B',stem+'.py',lab,cache],stem+'.txt')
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
                    if f.startswith('#'):
                        assert page.locator(f).count()==1
                        continue
                    dest=(here/f).resolve()
                    assert dest.is_file() and dest.is_relative_to(root)
            links(root)


            from math import pi,cos
            from collections import Counter
            assert value('outcome')=='23 of 109'
            for ident,n in [('front',1),('back',23),('all',23)]:
                page.click('#'+ident)
                assert value('outcome')==str(n)+' of 109'
                ok()
            oldmask=31
            for i in range(32):
                mask=31^(i^(i>>1))
                if i:
                    page.locator('#chooser button').nth((oldmask^mask).bit_length()-1).click()
                oldmask=mask
                groups=Counter(k&mask for k in [1,4,22,2,2,6,6]+[7]*16 if k&mask)
                n=sum(groups.values())
                gain=sum(x//2 for x in groups.values())
                assert value('outcome')==str(n)+' of 109'
                assert page.locator('#dots .on').count()==n and page.locator('#dots i').count()==109
                assert value('units')==str(gain)+' of 109' and value('points')==f'{100*gain/109:.2f}'
                ok()
            for i,nums in enumerate([(40,61,8),(43,60,6),(43,60,6),(107,0,2)]):
                page.locator('#rules button').nth(i).click()
                assert tuple(int(value(v)) for v in ('correct','tie','wrong'))==nums
                assert float(value('score'))==nums[0]+nums[1]/2
                ok()
            for i in range(16):
                page.locator('#phase').fill(str(i))
                a=cos(i*pi/8)*(1-cos(pi/8))/2
                b=cos(pi/8)*a
                assert abs(float(value('change1'))-a)<0.000005
                assert abs(float(value('change2'))-b)<0.000005
                assert ('breaks' in value('verdict'))==(b-a>1e-12)
                ok()
            page.click('#high')
            assert value('site')=='8 / 15'
            page.click('#zero')
            assert value('site')=='0 / 15'
            links(root)
            page.close()
        browser.close()
        print('Four widths, 32 lead settings, four rankings, 16 charge sites and local links passed.')
print('PASS')
