"""Build the original 17 local dependencies in order, without a prebuilt project."""
import os,sys,subprocess as sp,hashlib,shutil
from pathlib import Path
from tempfile import TemporaryDirectory

base=Path(__file__).resolve().parent
def library(out):
    env=os.environ.copy()
    env['LEAN_PATH']=os.pathsep.join([str(out)]+[x for x in env['LEAN_PATH'].split(os.pathsep) if x and not (Path(x)/'InsideKernel').exists()])
    env['LEAN_NUM_THREADS']='4'
    modules=(base/'modules.txt').read_text().split()
    assert len(modules)==17 and set(modules)=={p.stem for p in (base/'InsideKernel').glob('*.lean')}
    work=out/'InsideKernel'
    work.mkdir(parents=True,exist_ok=True)
    for module in modules:
        n='InsideKernel/'+module
        p=base/(n+'.lean')
        shutil.copyfile(p,out/(n+'.lean'))
        cmd=['lean','-j4','-o',n+'.olean',n+'.lean']
        run=sp.run(cmd,cwd=out,env=env,stdout=sp.PIPE,stderr=sp.STDOUT,encoding='utf8')
        if run.returncode:
            print(run.stdout)
            raise SystemExit('Failed to compile '+n)
        print('Built',n,hashlib.sha256(p.read_bytes()).hexdigest(),'diagnostic lines',len(run.stdout.splitlines()),flush=True)
    return env

def main():
    with TemporaryDirectory(prefix='bo96law-') as name:
        out=Path(name)
        env=library(out)
        shutil.copyfile(base/'Origin.lean',out/'Origin.lean')
        sp.run(['lean','-j4','-DwarningAsError=true','Origin.lean'],cwd=out,env=env,check=True)
if __name__=='__main__':main()
