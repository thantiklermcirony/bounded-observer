"""Check R89, keeping inherited R88 material pinned and separate."""
import argparse, hashlib, os, re, shutil, subprocess as sp, sys
from pathlib import Path
from tempfile import TemporaryDirectory

root=Path(__file__).resolve().parent
args=argparse.ArgumentParser()
args.add_argument('--lean',action='store_true')
args.add_argument('--display',action='store_true')
args.add_argument('--portable',action='store_true')
args.add_argument('--browser',type=Path,help='Optional path to a Chromium executable for local layout tests')
opt=args.parse_args()
if not __debug__ or opt.portable and (opt.display or opt.lean or opt.browser):
    raise RuntimeError('Enable assertions and run --portable alone')
env=dict(os.environ, PYTHONUTF8='1', OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1',
         MKL_NUM_THREADS='1', NUMEXPR_NUM_THREADS='1', PYTHONDONTWRITEBYTECODE='1')
refs={'Baseline':(1397,'0641d5c439be103951a01297928c129a46ba0d84d9fb80211014aadf1ea74c12')}
lean={'Speed':6,'Equality':3,'Rigidity':2,'Lens':6,'Tape':8,'Witness':6}
scripts={n+'/check.py':n+'/results.txt' for n in ['Clock','Early','Gates','Box','Tape','Local','Witness','Device']}
scripts['Witness/protocol.py']='Witness/protocol.txt'
scripts['Lens/robust.py']='Lens/robust.txt'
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
    assert {f for f in current if f.endswith('.py')}==set(scripts)|{'verify.py','Demo/check.py'}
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
    print(len(hashes),'file hashes matched. R88 baseline (1397 files) and local link targets passed.',flush=True)
def path(n):
    return (root/n)/(n+'.lean')
def run(cwd,cmd,saved,environment=env):
    r=sp.run(cmd,cwd=cwd,env=environment,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8')
    if r.returncode or r.stdout.strip()!=read(saved).strip():
        print(r.stdout[-2400:])
        raise SystemExit('Review output and versions for '+saved.name)
def replay():
    with TemporaryDirectory(prefix='R89-') as tmp:
        out=Path(tmp)
        e={**env,'LEAN_PATH':str(out)+os.pathsep+env.get('LEAN_PATH','')}
        if opt.lean:
            [source]=(root/'Baseline').rglob('BoundedObserver/Einstein.lean')
            module=out/'BoundedObserver'
            module.mkdir()
            for n in ('Tactics','Law','Einstein'):
                p=source.parent/(n+'.lean')
                shutil.copyfile(p,module/p.name)
                sp.run(['lean','-j4','-DwarningAsError=true','-o',str(module/(n+'.olean')),
                        'BoundedObserver/'+p.name],cwd=out,env=e,check=True)
                print('Compiled original',n,flush=True)
            for n in ('Horizon','Sharp'):
                p=root/'Baseline'/n/(n+'.lean')
                shutil.copyfile(p,out/p.name)
                run(out,['lean','-j4','-DwarningAsError=true','-o',n+'.olean',p.name],p.with_name('Lean-log.txt'),e)
                print('Rebuilt R88',n,flush=True)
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
        for script,report in scripts.items():
            p=root/script
            cmd=[sys.executable,'-B',p.name]
            run(p.parent,cmd,root/report)
            done+=1
            print(script,'matched.',flush=True)
    if opt.display:
        run(root/'Demo',[sys.executable,'-B','check.py'],root/'Demo/results.txt')
        print('Interactive models passed.',flush=True)
    if opt.browser:
        run(root/'Demo',[sys.executable,'-B','check.py','--browser',str(opt.browser.resolve())],root/'Demo/layout.txt')
        print('Browser layout checks passed.',flush=True)
    print('R89 passed.',sum(lean.values()),'new Lean reports.',done,'Python replays.',
          'Lean compiled.' if opt.lean else 'No fresh compilation.')
if __name__=='__main__':
    check()
    replay()
