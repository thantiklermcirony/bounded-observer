"""R155 offline replay. No access to earlier working directories is needed."""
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
lean_report('Triples', 'Triples', 22)
print(len(expected.splitlines()),"files matched. 22 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('check', 'local', 'rate', 'sky'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')
if opt.lean:
    for name in ('Triples',):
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


            from math import hypot
            for i in range(1,20):
                page.locator('#p'+str(i)).click()
                x,y,z=map(int,value('here').split('(')[1].split(')')[0].split(','))
                v=4*(x*x+y*y+z*z)
                assert list(map(int,value('one').split('  and  ')))==[4+v,7+v]
                assert list(map(int,value('two').split('  and  ')))==sorted([4+v+3*x*y,7+v-3*x*y])
                assert (value('two')!=value('one'))==(i==19)
                ok()
            tests=page.evaluate('''()=>{
              const $=s=>document.getElementById(s);
              const set=(s,x)=>{$(s).value=x;$(s).dispatchEvent(new Event('input'))};
              let data=[];
              for(let d=0;d<=25;d++)for(let r of [0,10,25,53,66,67,89,101,209,333,666,667,901,1000]){
                set('d',d);set('r',r);
                data.push([r/10,d/100,...['incoming','cost','surplus','variance','limit'].map(s=>Number($(s).textContent)),$('verdict').textContent])
              }
              return data
            }''')
            for r,d,i,o,s,v,l,msg in tests:
                a=hypot(1,3*r+d)
                b=hypot(1,r+d)+2*hypot(1,r-d)
                assert max(abs(i-a),abs(o-b),abs(s-(a-b)),abs(v-4*d*d),abs(l-2*d))<.00000501
                assert (a>b)==(msg=='Energy to spare')
            ok()
            page.close()
        browser.close()
        print('Four widths. 19 spectra and 364 energy comparisons per width. PASS')
print('PASS')
