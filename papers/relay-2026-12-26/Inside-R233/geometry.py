"""Distance-only curvature certificate and adversarial examples. Python 3.10+."""
from fractions import Fraction as F
from math import sin,cos,sinh,asin,asinh,sqrt
delta=F(1,200000)
r=F(2,5)
tol=delta*r
def side(curv,rad):
    if not curv:return sqrt(2)*rad
    k=sqrt(abs(curv))
    s,inv=(sin,asin) if curv>0 else (sinh,asinh)
    return 2*inv(s(k*rad)/sqrt(2))/k
def algebra():
    # Sphere. Use |cos(a)-cos(b)| <= |a^2-b^2|/2.
    root2=F(1415,1000)
    assert root2**2>2
    err=(2+delta/2)/2+(root2+delta/2)+4*(1+delta/2)
    assert err<7
    assert (F(22,7)/(2-delta))**2 < F(5,2)
    assert F(1,6)-F(2,45)*F(5,2)>=F(1,18)
    assert F(1,6)-F(2,45)*126*delta>F(7,43)
    # Negative curvature. u=q(1-delta/2), w=(sqrt(2)+delta)/(1-delta/2).
    w2=(2+2*root2*delta+delta**2)/(1-delta/2)**2
    assert w2<2+5*delta and w2<4
    assert (8-w2**2)/24 > F(1,7)
    assert F(5,2)*7/(1-delta/2)**2<18
    assert 43*delta/r**2 < F(1,256)
    return -18*delta/r**2,43*delta/r**2
def sample():
    a,b=algebra()
    print("r",r,"absolute tolerance",tol,"relative",delta)
    print("necessary curvature interval",a,b)
    print("decimal",float(a),float(b))
    print("K, side, signed difference vs flat, largest timing discrepancy")
    for k in [-1,-1/256,-1/10000,0,1/10000,1/256,1]:
        s=side(k,float(r))
        diff=s-side(0,float(r))
        assert abs(diff)>tol or a<=k<=b
        print(f"{k:+.8f} {s:.12f} {diff:+.12f} {abs(diff):.12f}")
    # Four vertices with six matched outer distances on a three-sphere.
    for w in [1/40,.1,.3,.5,.7,1]:
        diag=cos(2*w)
        edge=cos(sqrt(2)*w)
        lam=[1+2*edge+diag,1-diag,1-diag,1-2*edge+diag]
        assert min(lam)>0 and abs(sum(lam)-4)<1e-12
        radius=2*asin(sqrt((1-sqrt(lam[0]/4))/2))
        assert radius>w
        if w==1/40:print("four-site example, all six outer links identical, central radius",f"{radius*16:.12f}")
    print("Both curvature signs checked. Positive-curvature ambiguity with only four sites.")
if __name__=="__main__":sample()
