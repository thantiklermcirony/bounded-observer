"""Test a single, common shear on all 12 modes using the published strip calculation."""
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
from pathlib import Path
import sys
import json

here=Path(__file__).resolve().parent
source=here.parent/"inside-2026-12-20"/"clocks"
sys.path.insert(0,str(source))
from strip import Pure, D, K, N, H, covariances, direct
import numpy as np


def test(row):
    x,p,dx,dp=covariances(row["mass"])
    m=row["mass"]
    par=np.stack([row["U"],row["Z"]]).ravel()
    base=Pure(x,p)
    value,gradient=base.evaluate(par)
    _,slope=base.evaluate(par,(dx,dp))
    e=np.zeros_like(x)
    e[H-1,H]=1.
    xp=e@x+x@e.T
    pp=-e.T@p-p@e
    a=direct(m,xp,pp)
    assert abs(a+np.pi*p[H,H-1])<1e-12 and a>0
    energy=(pp.trace()+(2+m*m)*xp.trace()-2*np.diag(xp,1).sum())/2
    assert abs(energy)<1e-12
    _,frozen=base.evaluate(par,(xp,pp))
    assert abs(frozen-gradient[12])<1e-11 and abs(frozen)<1e-9
    outer=np.r_[0:D,K:N]
    residual=0
    for step in (-.02,.02):
        c=np.eye(N)+step*e
        ic=np.eye(N)-step*e
        xx,pp=c@x@c.T,ic.T@p@ic
        for old,new in [(x,xx),(p,pp)]:
            assert np.array_equal(old[np.ix_(outer,outer)],new[np.ix_(outer,outer)])
        # Deduct the shear from U[3,0]. This is not a numerical search.
        moved=par.copy()
        moved[12]-=step
        check=Pure(xx,pp).evaluate(moved)[0]
        residual=max(residual,abs(value-check))
        assert residual<1e-12
    return a,frozen,direct(m,dx,dp),slope,residual


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    rows=json.loads((source/"strip.json").read_bytes())["modes"]
    assert len(rows)==12
    y=np.array([test(r) for r in rows])
    w=np.array([r["weight"] for r in rows])
    a,g,d,s,_=w@y
    print("per-mode direct shear slope range",min(y[:,0]),max(y[:,0]))
    print("maximum absolute frozen slope",max(abs(y[:,1])))
    print("maximum transported entropy error",max(y[:,4]))
    print("integrated shear slopes, direct and frozen",a,g)
    print("original direct and strip changes",d,s)
    alpha=(s-d)/a
    assert abs(d+alpha*a-s)<1e-12 and abs(alpha*g)<1e-11
    print("common shear multiplier for equality",alpha)
    for q in (0,alpha,2*alpha):
        print("shear",q,"direct",d+q*a,"transported",s,"frozen",s+q*g)
    assert 0.8945<s/d<0.8947 and a>0
