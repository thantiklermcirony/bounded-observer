"""Early reader in the compact-seed experiment.
Use the same directed interval machinery as Quantum/check.py for the common late evolution.
"""
from pathlib import Path
import importlib.util
import sys
sys.dont_write_bytecode=True
spec=importlib.util.spec_from_file_location("late",Path(__file__).resolve().parents[1]/"Quantum/check.py")
q=importlib.util.module_from_spec(spec)
spec.loader.exec_module(q)
from fractions import Fraction as F
box=q.asbox
unit=q.unit
def around(x,r):
    return q.Ball(box(x-r).lo,box(x+r).hi)
def start(sign,z0,delta):
    y=q.initial(sign)
    z,t,p,x,v,w,b,U,E,B,L,J,r,D=[around(F(a.lo,unit),12*z0) for a in y]
    assert all(a.lo==a.hi for a in y)
    # First-exit enclosure for 0 <= z <= z0 with arbitrary monotone switching.
    z=q.Ball(0,box(z0).hi)
    s=q.Ball(0,unit)
    f=F(3,10)*(4*z*(1-z))*(4*z*(1-z))*(4*z*(1-z))
    fp=384*z*z*(1-z)*(1-z)*(1-2*z)
    g=x*(x*x-1)
    H=F(1,5)+f*D*g
    assert q.bounded(H,F(1,10),F(3,10))
    damping=r*q.inverse(t)
    G=F(3,4)*(p*p+v*v*U+b*b+H)*t
    P=(G+q.load*(1+s*(L-1)))*q.inverse(r)-F(1,4)*damping
    da=F(3,20)*q.inverse(p)
    assert q.bounded(da*r,F(1,2),F(2,3))
    assert q.bounded(P*q.inverse(r),F(7,10),F(4,5))
    rhs=[p*F(20,3),r,
         -damping*p-U*v*v/2-fp*g*D/2,
         v,(p-damping)*v-E*f*(3*x*x-1)*D/2,b,-damping*b-f*g*D/2,
         -p*U,p*E,P,P*L,L,L*q.load*s,b*D]
    for i,j in enumerate(rhs):
        assert q.bounded(da*j,-10,10)
        y[i]=y[i]+box(z0)*da*j
    y[0]=box(z0)
    assert 10*z0<F(1,1000) and y[1].lo>box(4+delta).hi
    return y

def whole(sign,z0,delta,N,d):
    y=start(sign,z0,delta)
    a=F(3,10)
    y,m1=q.advance("active",a,y,1-box(z0),N,d)
    t=y[1]
    assert q.bounded(t,F(46,10),F(49,10))
    P=t*y[6]
    if sign==1:assert q.bounded(P,F(1,1000),F(1,100))
    else:assert q.bounded(P,F(1,100),F(15,1000))
    y,m2=q.advance("free",a,y,5-t,N//6,d)
    z,A,p,x,v,w,b,U,E,B,L,J,r,D=y
    assert min(m1,m2)>0 and A.lo<=5*unit<=A.hi
    print("seed",sign,"end A",t.show(),"P",P.show(10),"J",J.show(12))
    return J
if __name__=="__main__":
    # Smooth interpolation s. For u in [0,1], one argument is (k+1)u/(1+ku).
    # z = u S'(y) dy/du <= 30 y^3(1-y)^3 + 30 y^4(1-y)^2/(1+k).
    # For k=100, y<=.1 if u<=.001. For k=10000, 1-y<=.1 above it.
    universal=F(30,64)+30*F(16,729)/101
    small=F(30,1000)+30*F(16,729)/101
    assert (universal+small)/2<F(26,100)
    j1,j2=F('1.49332091282'),F('1.49290518539')
    radius=F(1,10**8)
    eps=radius
    gap=F(22,7)/(j1-j2)
    mu=10**14
    c=gap/(2*mu)
    assert c<1
    transverse=F('4.01')*F(4,5)*F(26,100)+5*c*F(15,8)/eps
    assert transverse<F(9,10)<1-F(4,5)*eps-c
    assert 5*c*F(15,8)/eps<1-c
    prob=(gap*(radius+6*eps)/2)**2
    assert prob<F('8e-8')
    print("Max normalized transverse pressure bound %.9f" % float(transverse))
    for N,degree in ((144,10),(160,11)):
        print("Steps",N,"degree",degree)
        for sign,j in ((1,j1),(-1,j2)):
            val=whole(sign,2*eps,eps,N,degree)
            assert q.bounded(val,j-radius,j+radius)
    print("Single bit error upper %.11g" % float(prob))
    print("PASS")
