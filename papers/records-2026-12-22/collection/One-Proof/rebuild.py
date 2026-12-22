"""Build the exact public source prerequisites before checking WholeLaw.lean.
Run with Mathlib and its dependencies on LEAN_PATH, using the pinned Lean toolchain.
No dependency downloads or writes to earlier installations.
"""
from pathlib import Path
import os,re,subprocess,sys,tempfile,hashlib
d=Path(__file__).resolve().parent
os.chdir(d)
def rebuild(cache):
    env=dict(os.environ)
    paths=env.get('LEAN_PATH','').split(os.pathsep)
    env['LEAN_PATH']=os.pathsep.join([str(cache.resolve())]+[x for x in paths if x and not (Path(x)/'InsideKernel').is_dir()])
    done=set()
    def build(p):
        if p in done:return
        src=p.read_bytes()
        for f in re.findall(r'(?m)^import InsideKernel\.(\w+)',src.decode('utf8')):
            build(Path('InsideKernel')/(f+'.lean'))
        out=cache/p.with_suffix('.olean')
        out.parent.mkdir(exist_ok=True,parents=True)
        cmd=['lean','-j4','-o',str(out),str(p)]
        r=subprocess.run(cmd,capture_output=True,env=env)
        if r.returncode or b'sorry' in r.stdout+r.stderr:
            raise RuntimeError((r.stdout+r.stderr).decode('utf8',errors='replace'))
        print('verified',p.as_posix(),hashlib.sha256(src).hexdigest(),flush=True)
        done.add(p)
    build(Path('InsideKernel/Law.lean'))
    assert len(done)==17
    if '--base' in sys.argv:return
    check(env)
def check(env):
    r=subprocess.run(['lean','-j4','-DwarningAsError=true','WholeLaw.lean'],capture_output=True,env=env)
    if r.returncode or r.stderr:raise RuntimeError((r.stdout+r.stderr).decode('utf8',errors='replace'))
    expected=Path('WholeLaw-log.txt').read_text(encoding='ascii').splitlines()
    actual=r.stdout.decode('utf8').splitlines()
    assert actual==expected and len(expected)==Path('WholeLaw.lean').read_text(encoding='utf8').count('#print axioms')
    assert all(s.endswith('depends on axioms: [propext, Classical.choice, Quot.sound]') for s in actual)
    assert not re.search(r'\b(sorry|admit|axiom)\b',Path('WholeLaw.lean').read_text(encoding='utf8'))
    print(len(actual),'Lean declarations verified')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions.')
    if '--cache' in sys.argv:rebuild(Path(sys.argv[sys.argv.index('--cache')+1]))
    elif '--quick' in sys.argv:check(dict(os.environ))
    else:
        with tempfile.TemporaryDirectory() as tmp:rebuild(Path(tmp))
