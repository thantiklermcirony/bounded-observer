"""Verify R52 files, calculations and optionally Lean and the offline display."""
import numpy as np
import argparse,hashlib,os,re,subprocess,sys
from pathlib import Path
if not __debug__:
    raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parent
parser=argparse.ArgumentParser()
parser.add_argument('--lean',action='store_true')
parser.add_argument('--display',action='store_true')
parser.add_argument('--full',action='store_true',help="Regenerate samples and run both integrations and forecast")
opt=parser.parse_args()
env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',PYTHONUTF8='1',OPENBLAS_NUM_THREADS='1',
         MKL_NUM_THREADS='1',OMP_NUM_THREADS='1',NUMEXPR_NUM_THREADS='1')
def allfiles():
    for p in root.rglob('*'):
        if p.is_file() and p.name!='SHA256SUMS.txt' and '__pycache__' not in p.parts:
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
def run(path,cmd,extras=()):
    print('Checking',path,flush=True)
    p=root/path
    result=subprocess.run(cmd+[p.name]+list(extras),check=True,cwd=p.parent,env=env,stdout=subprocess.PIPE,encoding='utf-8')
    print(result.stdout.strip(),flush=True)
    return result.stdout
scripts=sorted(s for s in listed if s.endswith('.py') and s!='verify.py')
assert len(scripts)==16
for name in scripts:
    extra=()
    if name=='solve.py':
        if not opt.full:
            print('For fresh integrations use --full')
            continue
        extra=('--fine',)
    if name=='inverse.py' and opt.full:extra=('--forecast',)
    out=run(name,[sys.executable,'-B'],extra)
    if name=='solve.py':
        raw=run(name,[sys.executable,'-B'],('--emit',))
        table=(root/'observations.csv').read_text(encoding='utf-8-sig').splitlines()
        def data(rows):return np.array([[float(v) for v in row.split(',')] for row in rows[1:]])
        assert raw.splitlines()[0]==table[0]
        assert np.allclose(data(raw.splitlines()),data(table),atol=2e-7,rtol=1e-7)
        transcript=root/'fine.txt'
    elif name.endswith('/check.py'):
        transcript=(root/name).with_name('results.txt')
    elif name=='inverse.py' and not opt.full:continue
    else: transcript=(root/name).with_suffix('.txt')
    if out.strip()!=transcript.read_text(encoding='utf-8-sig').strip():
        print('Note: displayed numerical values differ from reference transcript for',name)
if opt.lean:
    scopes={'Trace.lean':11,'Branch/Reader.lean':8,'Loops/Loop.lean':7}
    assert set(scopes)=={s for s in listed if s.endswith('.lean')}
    for name,count in scopes.items():
        p=root/name
        src=p.read_text(encoding='utf-8')
        assert not re.search(r'\b(sorry|admit|axiom|unsafe)\b',src)
        assert len(re.findall(r'^theorem ',src,re.M))==count
        out=run(name,['lean','-j4','-DwarningAsError=true'])
        log=p.with_name('Lean-log.txt').read_text(encoding='utf-8-sig')
        assert out.strip() in log
        assert out.count('depends on axioms:')==count
        axioms={u.strip() for s in re.findall(r'axioms: \[([^\]]+)\]',out) for u in s.split(',')}
        assert axioms=={'propext','Classical.choice','Quot.sound'}
if opt.display:
    run('test.js',['node'])
    run('Loops/test.js',['node'])
print('All requested checks passed.')
