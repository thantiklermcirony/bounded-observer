"""Check R87, keeping inherited R86 material pinned and separate."""
import argparse, hashlib, os, re, shutil, subprocess as sp, sys
from pathlib import Path
from tempfile import TemporaryDirectory

root=Path(__file__).resolve().parent
args=argparse.ArgumentParser()
args.add_argument('--lean',action='store_true')
args.add_argument('--display',action='store_true')
args.add_argument('--portable',action='store_true')
args.add_argument('--data',type=Path,help='Path to the original replication ZIP')
opt=args.parse_args()
if not __debug__ or opt.portable and (opt.display or opt.lean or opt.data):
    raise RuntimeError('Enable assertions and run --portable alone')
env=dict(os.environ, PYTHONUTF8='1', OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1',
         MKL_NUM_THREADS='1', NUMEXPR_NUM_THREADS='1', PYTHONDONTWRITEBYTECODE='1')
refs={'Baseline':(1330,'a2147e97ce99ea67a19adaedd3e78c0330cbd775e952e6585dd952b15efc181b')}
lean={'Observer':9,'Location':7,'Questions':5,'Interview':3}
scripts={n+'/check.py':n+'/results.txt' for n in ['Observer','Questions','Reports']}
scripts['Reports/shuffle.py']='Reports/control.txt'
def read(p):
    return p.read_text(encoding='utf-8-sig')
def manifest(where):
    d={}
    for line in read(where/'SHA256SUMS.txt').splitlines():
        sha,f=line.split('  ',1)
        assert f not in d
        d[f]=sha
    return d
def check():
    hashes=manifest(root)
    actual={p.relative_to(root).as_posix():hashlib.sha256(p.read_bytes()).hexdigest()
            for p in root.rglob('*') if p.is_file() and p!=root/'SHA256SUMS.txt' and '__pycache__' not in p.parts}
    assert hashes==actual,sorted(k for k in set(hashes)|set(actual) if hashes.get(k)!=actual.get(k))[:12]
    current=set(hashes)
    for prefix,(n,sha) in refs.items():
        fixed={prefix+'/'+k:d for k,d in manifest(root/prefix).items()}
        fixed[prefix+'/SHA256SUMS.txt']=sha
        assert len(fixed)==n and fixed=={k:v for k,v in hashes.items() if k.startswith(prefix+'/')}
        current-=set(fixed)
    assert {f for f in current if f.endswith('.lean')}=={path(n).relative_to(root).as_posix() for n in lean}
    assert {f for f in current if f.endswith('.py')}==set(scripts)|{'verify.py'}
    assert {f for f in current if f.endswith('.html')}=={'Demo/index.html'}
    for f in hashes:
        p=root/f
        if p.suffix=='.md' and f in current:
            assert not re.search(r'(?m)^\$$',read(p)) and read(p).count('$$')%2==0,f
        if p.suffix not in ('.md','.html'):
            continue
        pat=r'\]\(([^ )]+)\)' if p.suffix=='.md' else r"""(?:href|src)=["']([^'"]+)["']"""
        for link in re.findall(pat,read(p)):
            if link.startswith(('#','https:','http:','data:','mailto:')):
                continue
            target=(p.parent/link.split('#')[0]).resolve()
            assert target.is_file() and target.is_relative_to(root),(f,link)
    print(len(hashes),'file hashes matched. R86 baseline (1330 files) and local link targets passed.',flush=True)
def path(n):
    return (root/n)/(n+'.lean')
def run(cwd,cmd,saved,environment=env):
    r=sp.run(cmd,cwd=cwd,env=environment,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8')
    if r.returncode or r.stdout.strip()!=read(saved).strip():
        print(r.stdout[-2400:])
        raise SystemExit('Review output and versions for '+saved.name)
def replay():
    with TemporaryDirectory(prefix='R87-') as tmp:
        out=Path(tmp)
        e={**env,'LEAN_PATH':str(out)+os.pathsep+env.get('LEAN_PATH','')}
        for n,count in lean.items():
            p=path(n)
            s=read(p)
            log=p.with_name('Lean-log.txt')
            lines=read(log).strip().splitlines()
            assert not re.search(r'\b(sorry|admit|axiom|native_decide)\b',s),n
            assert len(lines)==count==s.count('#print axioms'),n
            for line in lines:
                if re.fullmatch(r"'(.+)' does not depend on any axioms",line):
                    continue
                m=re.fullmatch(r"'(.+)' depends on axioms: \[(.*)\]",line)
                assert m and set(m.group(2).split(', '))<={'propext','Classical.choice','Quot.sound'},line
            if opt.lean:
                shutil.copyfile(p,out/p.name)
                run(out,['lean','-j4','-DwarningAsError=true','-o',n+'.olean',p.name],log,e)
            print(n,count,'compiled.' if opt.lean else 'reports.',flush=True)
    done=0
    if not opt.portable:
        if not opt.data:
            print('Skipping the two human data runs. Supply --data and the original ZIP to include them.')
        for script,report in scripts.items():
            p=root/script
            cmd=[sys.executable,'-B',p.name]
            if script.startswith('Reports/'):
                if not opt.data: continue
                cmd.append(str(opt.data.resolve()))
            run(p.parent,cmd,root/report)
            done+=1
            print(script,'matched.',flush=True)
    if opt.display:
        run(root/'Demo',['node','check.js'],root/'Demo/checks.txt')
        print('Interactive models passed.',flush=True)
    print('R87 passed.',sum(lean.values()),'new Lean reports.',done,'Python replays.',
          'Lean compiled.' if opt.lean else 'No fresh compilation.')
if __name__=='__main__':
    check()
    replay()
