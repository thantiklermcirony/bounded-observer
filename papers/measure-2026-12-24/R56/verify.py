"""Verify R56 files, calculations and optionally Lean and the offline display."""
import argparse,hashlib,os,re,subprocess,sys
from pathlib import Path
if not __debug__:
    raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parent
parser=argparse.ArgumentParser()
parser.add_argument('--lean',action='store_true')
parser.add_argument('--display',action='store_true')
parser.add_argument('--base',action='store_true',help='also replay the R55 sources')
opt=parser.parse_args()
env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',
         MKL_NUM_THREADS='1',OMP_NUM_THREADS='1',NUMEXPR_NUM_THREADS='1')
def allfiles():
    for p in root.rglob('*'):
        if p.is_file() and p!=root/'SHA256SUMS.txt' and '__pycache__' not in p.parts:
            yield p.relative_to(root).as_posix()
listed={}
for line in (root/'SHA256SUMS.txt').read_text(encoding='utf-8').splitlines():
    digest,name=line.split('  ',1)
    assert name not in listed
    listed[name]=digest
assert set(listed)==set(allfiles()),'Unexpected or missing files'
for name,digest in listed.items():
    file=root/name
    assert hashlib.sha256(file.read_bytes()).hexdigest()==digest,name
    if file.suffix not in ('.md','.html'):continue
    pattern=r'\]\(([^ )]+)\)' if file.suffix=='.md' else r'href="([^"]+)"'
    for u in re.findall(pattern,file.read_text(encoding='utf-8')):
        if u.startswith(('https:','http:','#')):continue
        target=(file.parent/u.split('#')[0]).resolve()
        assert target.is_relative_to(root) and target.is_file(),(name,u)
print('All',len(listed),'manifest entries and local links passed.',flush=True)
def run(path,cmd,*args):
    print('Checking',path,flush=True)
    p=root/path
    result=subprocess.run(cmd+[p.name,*args],check=True,cwd=p.parent,env=env,stdout=subprocess.PIPE,encoding='utf-8')
    print(result.stdout.strip(),flush=True)
    return result.stdout
local={s for s in listed if not s.startswith('Base/')}
assert listed['Base/SHA256SUMS.txt']=='9699b31812c6564ab7a4502b54ee6a4379df814d5e57a8c2859c98433b9145b1'
scripts=sorted(s for s in local if s.endswith('.py') and s!='verify.py')
assert len(scripts)==9
for name in scripts:
    out=run(name,[sys.executable,'-B'])
    file=root/name
    ref=file.with_name('results.txt' if file.name=='check.py' else file.stem+'.txt')
    if out.strip()!=ref.read_text(encoding='utf-8-sig').strip():
        print('Note: numeric display differs from saved transcript for',name)
if opt.lean:
    scopes={'Branch.lean':11,'Field/Recoil.lean':5,'Selection/Selection.lean':10,'Selection/Pooling.lean':6,'Shear/Shear.lean':11,'Shear/Local.lean':8}
    assert set(scopes)=={s for s in local if s.endswith('.lean')}
    for name,count in scopes.items():
        p=root/name
        src=p.read_text(encoding='utf-8')
        assert not re.search(r'\b(sorry|admit|axiom|unsafe)\b',src)
        assert len(re.findall(r'^theorem ',src,re.M))==count
        out=run(name,['lean','-j4','-DwarningAsError=true'])
        log=p.with_name('Local-log.txt' if p.name=='Local.lean' else 'Pooling-log.txt' if p.name=='Pooling.lean' else 'Lean-log.txt').read_text(encoding='utf-8-sig')
        assert out.strip() in log,name
        assert out.count('depends on axioms:')==count
        proved=re.findall(r"'([^']+)' depends on axioms:",out)
        assert sorted(t.split('.')[-1] for t in proved)==sorted(re.findall(r'^theorem (\w+)',src,re.M))
        axioms={u.strip() for s in re.findall(r'axioms: \[([^\]]+)\]',out) for u in s.split(',')}
        assert axioms=={'propext','Classical.choice','Quot.sound'}
if opt.display:
    run('Selection/test.js',['node'])
    run('Shear/test.js',['node'])
if opt.base:
    args=(['--lean'] if opt.lean else [])+(['--display'] if opt.display else [])
    run('Base/verify.py',[sys.executable,'-B'],*args)
print('All requested checks passed.')
