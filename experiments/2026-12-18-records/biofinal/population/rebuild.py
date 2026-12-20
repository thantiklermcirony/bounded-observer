"""Run the analyses from the bundled observations. GPL-3.0-only."""
from pathlib import Path
import subprocess,sys,os
root=Path(__file__).resolve().parent
assert __debug__
os.environ.update(MKL_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1')
for program in ['measure','check','verify_tuning','chart']:
    subprocess.run([sys.executable,'-B',str(root/(program+'.py'))],check=True)
