"""Run without network. Use a clean copy, since outputs are regenerated."""
import subprocess,sys,os
from pathlib import Path
if not __debug__:raise RuntimeError('Run with assertions enabled')
home=Path(__file__).resolve().parent
os.environ.update(OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',OMP_NUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1')
for k in ['forecast','boundary','shape','reset','envelope','depth','flanks/flanks','flanks/check_local inputs','carrier/carrier inputs','carrier/contrast inputs','carrier/check inputs','verification/prior_pairs .','verification/verify .','proposal/pilot design']:
 name,*args=k.split()
 print('Testing',name,flush=True)
 with (home/'results'/(name.replace('/','_')+'.txt')).open('w') as f:
    subprocess.run([sys.executable,'-B',name+'.py',*args],cwd=home,check=True,stdout=f)
print('Finished.')
