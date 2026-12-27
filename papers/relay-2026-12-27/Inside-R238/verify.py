"""R238 offline replay. Lean mode requires the pinned Mathlib environment."""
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
reports={'Record':27}
for name,count in reports.items():lean_report(name,name+'238',count)
assert sum(reports.values())==27
print(len(expected.splitlines()),"files matched. 27 saved dependency reports. Local Markdown links checked.",flush=True)
def run(command,out):
    r=sp.run(command,cwd=root,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8',
             env=dict(os.environ,PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    if r.returncode or r.stdout.strip()!=read(out).strip():
        print(r.stdout)
        raise RuntimeError('Inspect '+out)
    print(out,'matched.',flush=True)
if not opt.portable:
    for name in ('pulse','flag','reference','gravity','network','impedance'):
        run([sys.executable,'-B',name+'.py'],name+'.txt')

if opt.lean:
    import tempfile
    with tempfile.TemporaryDirectory(prefix='compiled238-') as tmp:
        os.environ['LEAN_PATH']=tmp+os.pathsep+os.environ.get('LEAN_PATH','')
        for name in reports:
            run(['lean','-j4','-DwarningAsError=true','-o',str(Path(tmp)/(name+'.olean')),name+'.lean'],name+'-log.txt')


for link in re.findall(r'href="([^"]+)"',read("index.html")):
    assert (root/link).is_file() and (root/link).resolve().is_relative_to(root)
for p in root.glob("*.md"):
    cols=None
    for line in read(p).splitlines():
        if line.startswith('|'):
            if cols is None:cols=line.count('|')
            assert cols==line.count('|'),(p,line)
        else:cols=None
print("Local links match.",flush=True)
import json
rows=[[int(s[0]),float(s[1]),float(s[2])] for l in read('flag.txt').splitlines()[4:10] for s in [l.split()]]
saved=json.loads(read('index.html').split('id="table">')[1].split('</script>')[0])
assert saved==rows and [r[0] for r in rows]==[32,64,128,256,512,1024]
if opt.browser:
    import math
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pl:
        browser=pl.chromium.launch(executable_path=opt.browser,headless=True)
        for width in (320,390,800,1280):
            page=browser.new_page(viewport={'width':width,'height':900})
            errors=[]
            page.on('pageerror',lambda e:errors.append(str(e)))
            page.goto((root/'index.html').as_uri())
            vals=page.evaluate("""() => {
                const r=id=>document.getElementById(id), a=[];
                for(let j=510;j<=990;j++){
                   r('target').value=j;r('target').dispatchEvent(new Event('input'));
                   if(document.documentElement.scrollWidth>innerWidth)throw Error('overflow')
                   a.push([j,parseFloat(r('need').textContent)])
                }
                return a
            }""")
            for j,need in vals:
                p=j/1000
                k=max(1,math.ceil(math.pi/math.acos(2*p-1)-2-1e-10))
                lo=(1+math.cos(math.pi/(k+1)))/2
                hi=(1+math.cos(math.pi/(k+2)))/2
                assert abs(need-((k-1)**2/2+(p-lo)/(hi-lo)*(k-.5)))<.000501
            tests=page.evaluate("""() => {
                const el=id=>document.getElementById(id),out=[];
                for(let j=0;j<6;j++){
                  el('n').value=j;el('n').dispatchEvent(new Event('input'));
                  for(let i=0;i<4;i++){
                    el('shared').click()
                    const agree=el('arrow1').textContent===el('arrow2').textContent;
                    if(el('bit').textContent!==(agree?'FLAG 0':'FLAG 1'))throw Error('flag')
                    if(document.documentElement.scrollWidth>innerWidth)throw Error('overflow')
                    out.push([j,+el('nlabel').textContent,...el('score').textContent.match(/[.0-9]+%/g).map(parseFloat)])
                    el('separate').click()
                    if(el('bit').textContent!=='0 or 1'||!el('score').textContent.includes('50%'))throw Error('alignment')
                    el(i%2?'both':'one').click()
                  }
                }
                return out
            }""")
            for j,n,err,joint in tests:
                assert n==rows[j][0] and abs(err-100*rows[j][1])<.000051 and abs(joint-100*rows[j][2])<.000051
            assert len(vals)==481 and len(tests)==24 and not errors,errors
            page.close()
            print('Browser',width,'px. 481 energy targets and 24 paired alignment settings passed.')
        browser.close()
print("R238 replay complete.")
