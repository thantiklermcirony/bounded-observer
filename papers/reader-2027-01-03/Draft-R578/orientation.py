"""Four GRBs, one trial orientation. Run with NumPy and SciPy."""
import csv
from pathlib import Path
import numpy as np
import scipy
from scipy.optimize import minimize
from scipy.spatial.transform import Rotation

with (Path(__file__).parent/'sky.csv').open() as f:
    rows=list(csv.DictReader(f))
def col(key):
    return np.array([float(row[key]) for row in rows])
ra,dec=map(np.radians,map(col,['ra_j2000_deg','dec_j2000_deg']))
L=col('total_calibrated_ml995_1e10GeV')
rays=np.stack([np.cos(ra)*np.cos(dec),np.sin(ra)*np.cos(dec),np.sin(dec)],axis=1)
z=rays[1]
x=np.array([-np.sin(ra[1]),np.cos(ra[1]),0.])
y=np.cross(z,x)
base=np.array([x,y,z])

def orient(w):
    return Rotation.from_euler('xyz',w[:3]).as_matrix() @ base
def scores2(w):
    n=rays@orient(w).T
    return (2./3)*L**2*(1-(n**4).sum(axis=1))
def constraints(w):
    return w[3]-scores2(w)
def objective(w):
    return w[3]
best=np.inf
success=0
for a in np.linspace(-np.pi/4,np.pi/4,41):
    w=[0,0,a,.2]
    res=minimize(objective,w,method='SLSQP',bounds=[(-.2,.2),(-.2,.2),(-np.pi/4,np.pi/4),(0,.5)],
                 constraints=[dict(type='ineq',fun=constraints)],options={'ftol':1e-13,'maxiter':300})
    success+=int(res.success)
    value=scores2(res.x).max()
    if value<best:
        best=value
        trial=res.x.copy()
R=orient(trial)
assert np.linalg.norm(R@R.T-np.eye(3))<1e-13 and abs(np.linalg.det(R)-1)<1e-13
n=rays@R.T
# Independent evaluation avoids subtractive cancellation near an axis
s=(2/np.sqrt(3))*L*np.sqrt(np.sum((n*np.roll(n,1,axis=1))**2,axis=1))
np.testing.assert_allclose(s*s,scores2(trial),rtol=0.,atol=1e-13)
print("NumPy",np.__version__,"SciPy",scipy.__version__,"solver successes",success,"/ 41")
print("R sends J2000 source columns to rotated columns")
for v in R:print(" ".join(f"{p: .15f}" for p in v))
print("GRB      L         n1                n2                n3               score (1e10 GeV)")
for row,l,v,t in zip(rows,L,n,s):
    print(f'{row["grb"]:8} {l:.2f}'," ".join(f"{p: .14f}" for p in v),f"{t:.14f}")
print("upper bound from trial orientation",f"{max(s)*1e10:.5f} GeV")
