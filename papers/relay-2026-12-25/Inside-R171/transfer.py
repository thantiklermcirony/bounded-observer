"""Exact three-port tests with four scalars and one Abelian gauge pair.
Flattened entries q[4], k[4][3], D[3], B[3]. Python 3.
"""
from fractions import Fraction as Q
from random import Random

def plus(*args):return tuple(map(sum,zip(*args,strict=True)))
def scale(c,v):return tuple(c*x for x in v)
def sub(x,y):return plus(x,scale(-1,y))
def dot(x,y):return sum(a*b for a,b in zip(x,y,strict=True))
def cross(x,y):
    return tuple(x[i-2]*y[i-1]-x[i-1]*y[i-2] for i in range(3))
def parts(z):
    return z[:4],[z[t:t+3] for t in range(4,16,3)],z[16:19],z[19:]
def j(z):
    q,k,D,B=parts(z)
    return plus(cross(D,B),*(scale(qi,ki) for qi,ki in zip(q,k)))
def shear(z,dress,form):
    # L_01=(1,0), L_23=(0,dress), alternating coefficient form.
    q,(a,b,c,d),D,B=parts(z)
    U,V=cross(a,b),cross(c,d)
    R=(dot(b,B),-dot(a,B),-dress*dot(d,D),dress*dot(c,D))
    C=scale(dress,(dot(b,V),-dot(a,V),-dot(d,U),dot(c,U)))
    b4=scale(form,(dot(b,V),-dot(a,V),dot(d,U),-dot(c,U)))
    return U+scale(dress,V),R,C,b4

def W(z,dress,form,s=1):
    omega,R,C,b=shear(z,dress,form)
    w=plus(z[:4],scale(s,R),scale(Q(1,2),C),scale(s,b))+z[4:16]+plus(z[16:],scale(s,omega))
    assert j(z)==j(w)
    return w
def matrix(Z):
    twice=scale(Q(2,3),plus(*Z))
    return tuple(sub(twice,z) for z in Z)
def gate(Z,d,f):
    return tuple(W(y,d,f,-1) for y in matrix([W(x,d,f) for x in Z]))
def jtot(Z):return plus(*map(j,Z))
def cost(Z,d,f):
    ys=[W(x,d,f) for x in Z]
    return sum(dot(y,y) for y in ys)/2

def sample(r):
    return tuple(Q(r.randrange(-3,4),3) for _ in range(22))
def suite():
    rng=Random(171)
    zero=(Q(0),)*22
    a=Q(2,3)
    for d,f in [(0,0),(1,0),(0,Q(2,3)),(1,Q(2,3))]:
        changes=0
        for _ in range(24):
            x=sample(rng)
            Z=(x,sample(rng),sample(rng))
            T=gate(Z,d,f)
            assert jtot(T)==jtot(Z) and cost(T,d,f)==cost(Z,d,f)
            assert gate(T,d,f)==Z and plus(*T)[4:]==plus(*Z)[4:]
            changes+=int(plus(*T)[:4]!=plus(*Z)[:4])
            y=gate((x,zero,zero),d,f)[1]
            omega,R,C,b=shear(x,d,f)
            assert y[16:]==plus(scale(a,x[16:]),scale(a*(1-a),omega))
            assert y[:4]==plus(scale(a,x[:4]),scale(a*(1-a),R),
                scale(a*(1-a)**2/2,C),scale(a*(1-a*a),b))
            # Verify the crossed experiment on the first spatial direction.
            # Inverse increments in distinct output ports must be affine on this slice.
            def direction():
                v=sample(rng)
                return tuple(t if i in (0,1,2,3,4,7,10,13,17,18,20,21) else Q(0)
                             for i,t in enumerate(v))
            u,v=direction(),direction()
            def P(i,l):
                return gate((plus(T[0],scale(i,u)),plus(T[1],scale(l,v)),T[2]),d,f)
            assert all(plus(b0,c0)==plus(a0,d0) for a0,b0,c0,d0 in
                       zip(Z,P(1,0),P(0,1),P(1,1)))
            assert cost(Z,d,f)+cost(P(1,1),d,f)==cost(P(0,1),d,f)+cost(P(1,0),d,f)
        assert (changes==0)==(d==f==0)
        print("L23, four-form",d,f,"raw q changes",changes,"out of 24")
    # A single compatible nonlinear background. q=p=D=B=0,
    # gradients e2,e3. W adds D=e1. Raw reflection changes the quartic term.
    x=tuple(map(Q,(0,0,0,0, 0,1,0, 0,0,1, 0,0,0, 0,0,0, 0,0,0,0,0,0)))
    Z=(x,zero,zero)
    assert jtot(Z)==(0,0,0)
    raw=matrix(Z)
    proper=gate(Z,0,0)
    assert cost(raw,0,0)-cost(Z,0,0)==Q(-8,27)
    assert cost(proper,0,0)==cost(Z,0,0) and plus(*proper)==x
    assert proper[1][16]==Q(2,9)
    print("Unit gradient pair, energy",cost(Z,0,0),"raw difference",
           cost(raw,0,0)-cost(Z,0,0),"dressed difference",cost(proper,0,0)-cost(Z,0,0))
    print("D output on second port",proper[1][16])
    print("PASS")
if __name__=='__main__':
    if not __debug__:raise RuntimeError("Enable assertions")
    suite()
