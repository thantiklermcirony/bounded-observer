"""Check R96 and pin the R95 files."""
import argparse, hashlib, os, re, shutil, subprocess as sp, sys
from pathlib import Path
from tempfile import TemporaryDirectory

root=Path(__file__).resolve().parent
args=argparse.ArgumentParser()
mode=args.add_mutually_exclusive_group()
mode.add_argument('--lean',action='store_true')
mode.add_argument('--joined',action='store_true',help='One compilation of all three source bodies')
args.add_argument('--source',action='store_true',help='Build the 17 bundled sources for InsideKernel.Law first')
args.add_argument('--display',action='store_true')
args.add_argument('--portable',action='store_true')
args.add_argument('--browser',type=Path,help='Optional path to a Chromium executable for local layout tests')
opt=args.parse_args()
if not __debug__ or opt.portable and (opt.display or opt.lean or opt.joined or opt.source or opt.browser):
    raise RuntimeError('Enable assertions and run --portable alone')
env=dict(os.environ, PYTHONUTF8='1', OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1',
         MKL_NUM_THREADS='1', NUMEXPR_NUM_THREADS='1', PYTHONDONTWRITEBYTECODE='1')
if opt.source and not (opt.joined or opt.lean): raise RuntimeError('use --source with --lean or --joined')
lean={'Origin':5,'Lines':5,'Compare':4,'Rank':7}
scripts={n+'/check.py':n+'/results.txt' for n in [
         'Origin','Exchange','Lines','Compare','Opposite','Batch','Spectrum','Finite','Collision','Poisson','Field']}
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
    old='Earlier/R95/'
    earlier={old+f:v for f,v in manifest(root/old).items()}
    earlier[old+'SHA256SUMS.txt']='977ae7292f7dbb81300f46e537916d21f85f7dd63e13ca8841eb8351ce07acc0'
    assert len(earlier)==55 and earlier=={k:v for k,v in hashes.items() if k.startswith(old)}
    current-=set(earlier)
    modules=read(root/'Origin/modules.txt').split()
    assert len(set(modules))==len(modules)==17
    sources={'Origin/InsideKernel/'+s+'.lean' for s in modules}
    assert sources <= current
    current-=sources
    assert {f for f in current if f.endswith('.lean')}=={path(n).relative_to(root).as_posix() for n in lean}
    assert {f for f in current if f.endswith('.py')}==set(scripts)|{'verify.py','Demo/check.py','Origin/rebuild.py'}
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
    print(len(hashes),'file hashes matched. R95 pinned (55 files) and local link targets passed.',flush=True)
def path(n):
    return (root/n)/(n+'.lean')
def run(cwd,cmd,saved,environment=env):
    r=sp.run(cmd,cwd=cwd,env=environment,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8')
    if r.returncode or r.stdout.strip()!=read(saved).strip():
        print(r.stdout[-2400:])
        raise SystemExit('Review output and versions for '+saved.name)
def replay():
    with TemporaryDirectory(prefix='R96-') as tmp:
        out=Path(tmp)
        e={**env,'LEAN_PATH':str(out)+os.pathsep+env.get('LEAN_PATH','')}
        if opt.source:
            sys.path.insert(0,str(root/'Origin'))
            from rebuild import library
            e=library(out)
        parts=['import InsideKernel.Law']
        expected=[]
        imports={'Origin':'InsideKernel.Law','Compare':'Lines'}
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
            if opt.joined:
                head,body=s.split('\n',1)
                assert head=='import '+imports.get(n,'Mathlib')
                parts.append(body)
                expected.extend(lines)
            if opt.lean:
                shutil.copyfile(p,out/p.name)
                run(out,['lean','-j4','-DwarningAsError=true','-o',n+'.olean',p.name],log,e)
            print(n,count,'compiled.' if opt.lean else 'reports.',flush=True)
        if opt.joined:
            (out/'R96.lean').write_text('\n'.join(parts),encoding='utf8')
            saved=out/'expected.txt'
            saved.write_text('\n'.join(expected),encoding='utf8')
            run(out,['lean','-j4','-DwarningAsError=true','-o','R96.olean','R96.lean'],saved,e)
            print('Joined compilation matched all 21 axiom reports.',flush=True)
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
    print('R96 passed. 20 new Lean reports plus the original theorem.',done,'Python replays.',
          'Lean compiled.' if opt.lean or opt.joined else 'No fresh compilation.')
if __name__=='__main__':
    check()
    replay()
