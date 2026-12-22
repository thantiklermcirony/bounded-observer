"""Rebuild the kernel and all proof layers in import order."""
from pathlib import Path
import os,sys,subprocess,tempfile,hashlib,re

def rebuild(cache):
    root=Path(__file__).resolve().parent
    env=dict(os.environ)
    rem=[x for x in env.get('LEAN_PATH','').split(os.pathsep) if x and not
         any((Path(x)/s).exists() for s in ['InsideKernel','ThreeWaits.olean','Masks.olean','Ports.olean'])]
    env['LEAN_PATH']=os.pathsep.join([str(cache.resolve())]+rem)
    done=set()
    def build(p):
        if p in done:return
        src=(root/p).read_bytes()
        for f in re.findall(r'(?m)^import ([\w.]+)',src.decode('utf8')):
            if not f.startswith('Mathlib'):
                build(Path(f.replace('.','/')+'.lean'))
        out=cache/p.with_suffix('.olean')
        out.parent.mkdir(exist_ok=True,parents=True)
        outer=len(p.parts)==1
        cmd=['lean','-j4',*(['-DwarningAsError=true'] if outer else []),'-o',str(out),str(p)]
        r=subprocess.run(cmd,capture_output=True,env=env,cwd=root)
        if r.returncode or b'sorry' in r.stdout+r.stderr or r.stderr:
            raise RuntimeError(str(p)+' '+(r.stdout+r.stderr).decode('utf8',errors='replace'))
        if outer:
            assert r.stdout.decode('utf8').splitlines()==(root/(p.stem+'-log.txt')).read_text(encoding='ascii').splitlines(),p
        print('verified',p.as_posix(),hashlib.sha256(src).hexdigest(),flush=True)
        done.add(p)
    build(Path('InsideKernel/Law.lean'))
    assert len(done)==17
    for name in ['Ports','Response','Masks','Within','Pulse','Filtered']:
        build(Path(name+'.lean'))
    assert done=={s.relative_to(root) for s in root.rglob('*.lean')},done
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions.')
    with tempfile.TemporaryDirectory() as tmp:rebuild(Path(tmp))
