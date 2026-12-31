"""The four-loop reduction uses the exact R475 finite certificate.
Re-run only the two n=256 branches. No external libraries beyond NumPy."""
from pathlib import Path
import sys
p=Path(__file__).resolve().parent
src=p.parent/'Draft-R475'
if not src.exists():
    src=p.parent/'R475-return'
sys.path.insert(0,str(src))
import finite
from fractions import Fraction as F
for s in [1,-1]:
    r=finite.run(256,s,True)
    assert r>F(99877666 if s==1 else 99801183,10**8)
print("R475 singlet coefficients reproduced for both signs.")
