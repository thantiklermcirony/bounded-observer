"""Generate opacity inputs and ordinary cross-checks. No CAMB perturbations sent to the new solver."""
import sys,os
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'Imprint'))
from plasma import *
rd=147.76460497
ct=.00033987793462
p=params(rd,ct)
res=camb.get_background(p)
# Logarithmic mesh for opacity, per inverse comoving ruler
z=np.expm1(np.linspace(0.,15.,7501))
rates=res.get_background_redshift_evolution(z,vars=['opacity'])['opacity']*rd
print('# CAMB 1.6.6, ln(1+z) = j/500, opacity per ruler')
for rate in rates:
    print('%.10e'%rate)
