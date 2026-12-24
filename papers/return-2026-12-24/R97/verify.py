"""Check R97 and pin the R96 files."""
import argparse, hashlib, os, re, shutil, subprocess as sp, sys
from pathlib import Path
from tempfile import TemporaryDirectory

root=Path(__file__).resolve().parent
args=argparse.ArgumentParser()
mode=args.add_mutually_exclusive_group()
mode.add_argument('--lean',action='store_true')
mode.add_argument('--joined',action='store_true',help='One compilation of all nine source bodies')
args.add_argument('--display',action='store_true')
args.add_argument('--portable',action='store_true')
args.add_argument('--browser',type=Path,help='Optional path to a Chromium executable for local layout tests')
opt=args.parse_args()
if not __debug__ or opt.portable and (opt.display or opt.lean or opt.joined or opt.browser):
    raise RuntimeError('Enable assertions and run --portable alone')
env=dict(os.environ, PYTHONUTF8='1', OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1',
         MKL_NUM_THREADS='1', NUMEXPR_NUM_THREADS='1', PYTHONDONTWRITEBYTECODE='1')
inherited={'Lines':5,'Compare':4}
current_lean={'Label':5,'Bank':8,'Still':5,'Sweep':4,'Limit':4,'Mask':6,'Gains':5}
lean={**inherited, **current_lean}
scripts={n+'/check.py':n+'/results.txt' for n in [
         'Label','Bank','Still','Twin','Calibrate','Clock','Bath','Alias','Sweep','Gap','Limit','Gains']}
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
    old='Earlier/R96/'
    earlier={old+f:v for f,v in manifest(root/old).items()}
    earlier[old+'SHA256SUMS.txt']='445644500609792c6120b7b83a0480bd7d1bacd93ea71281d1ec9908b09c33bc'
    assert len(earlier)==124 and earlier=={k:v for k,v in hashes.items() if k.startswith(old)}
    current-=set(earlier)
    assert {f for f in current if f.endswith('.lean')}=={path(n).relative_to(root).as_posix() for n in current_lean}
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
    print(len(hashes),'file hashes matched. R96 pinned (124 files) and local link targets passed.',flush=True)
def path(n):
    src=root/'Earlier/R96' if n in inherited else root
    return src/n/(n+'.lean')
def run(cwd,cmd,saved,environment=env):
    r=sp.run(cmd,cwd=cwd,env=environment,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8')
    if r.returncode or r.stdout.strip()!=read(saved).strip():
        print(saved, r.stdout[-2400:])
        raise SystemExit('Review output and versions for '+saved.name)
def replay():
    with TemporaryDirectory(prefix='R97-') as tmp:
        out=Path(tmp)
        e={**env,'LEAN_PATH':str(out)+os.pathsep+env.get('LEAN_PATH','')}
        parts=['import Mathlib']
        expected=[]
        imports={'Compare':'Lines','Label':'Compare','Still':'Lines','Limit':'Compare','Mask':'Compare'}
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
            (out/'R97.lean').write_text('\n'.join(parts),encoding='utf8')
            saved=out/'expected.txt'
            saved.write_text('\n'.join(expected),encoding='utf8')
            run(out,['lean','-j4','-DwarningAsError=true','-o','R97.olean','R97.lean'],saved,e)
            print('Joined compilation matched all 46 axiom reports.',flush=True)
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
    print('R97 passed. 37 new Lean reports plus 9 inherited.',done,'Python replays.',
          'Lean compiled.' if opt.lean or opt.joined else 'No fresh compilation.')
if __name__=='__main__':
    check()
    replay()
