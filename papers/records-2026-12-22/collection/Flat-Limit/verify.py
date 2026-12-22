"""Replay after fetch_inputs.py, or with the verified files in the chosen directory."""
from pathlib import Path
import os,sys,subprocess
path=Path(__file__).resolve().parent
data=str(Path(sys.argv[1]).resolve())
os.environ.update(OPENBLAS_NUM_THREADS='2',PYTHONUTF8='1')
files=['four','five','receiver','before','lhcb','series','cell_maps','spectrum','inertia','two_windows']
for i,name in enumerate(files,1):
    source=path/(name+'.py')
    ref=path/('counts.json' if name=='series' else name+'.txt')
    args=[sys.executable,'-B',str(source)]+([data] if i>3 else [])
    ans=subprocess.check_output(args,cwd=path,text=True,encoding='utf8')
    if ans!=ref.read_text(encoding='utf8'):
        import difflib
        msg=list(difflib.unified_diff(ref.read_text(encoding="utf8").splitlines(),ans.splitlines(),n=0))
        print('\n'.join(msg[:8]))
        raise ValueError('Numerical replay differs. Check versions and rounding in '+name)
    print(name,'matched',len(ans.splitlines()),'lines',flush=True)
print('All ten replays matched.')
