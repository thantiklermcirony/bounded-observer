"""Check a dimension-free four-tick forecast. No experimental input."""
import numpy as np
from math import sqrt, ceil, log
from fractions import Fraction as Q

def projection_phase(h, rng, fixed=None):
    def unit(n):
        return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
    R=unit(2*h)
    V=unit(h)
    if fixed is not None:
        R,V=fixed
    S=np.array([0,1,-1,0])/sqrt(2)
    J=np.kron(S[:,None],np.eye(h))
    w=np.eye(4).reshape(2,2,4).transpose(1,0,2).reshape(4,4)
    W=np.kron(w,np.eye(h))
    R2=np.kron(np.eye(2),R)
    R1=W@R2@W
    P=R1@J@J.T@R1.conj().T
    B=R2.conj().T@J@J.T@R2
    inner=lambda a,b:np.trace(a.conj().T@b).real/h
    def escape(n):
        T=np.kron(np.eye(4),np.linalg.matrix_power(V,n))
        return 1-inner(B,T@P@T.conj().T)
    y=[]
    p=[]
    for n in range(13):
        T=np.kron(np.eye(4),np.linalg.matrix_power(V,n))
        inv=1-np.linalg.norm(J.T@R2.conj().T@T@R1.conj().T@J)**2/h
        assert abs(escape(-n)-inv)<1e-11
        p.append(escape(n))
        y.append((escape(n)+inv)/2)
        assert abs(escape(n)-y[-1]) <= sqrt(2*y[0])+1e-10
    for c in [1/3,.5,1/sqrt(2),.92,1.]:
        A=8*c+12*c*c
        B=16*c*(1+c)**2
        k=4*c*(3+4*c)
        ell=16*c*c+8*c-1/(1+c)
        assert (p[4]>=p[0]+A*(p[2]-p[0])-B*p[1]+ell*p[0]
                -k*sqrt(max(0,p[0]*p[2]))-3e-10)
        assert y[4]>=y[0]+A*(y[2]-y[0])-B*y[1]-1e-10
    return np.array(y)


def equality(rng):
    Z=np.diag([1,-1])
    X=np.eye(2)[::-1]
    def read(flip):
        return sum(np.kron(np.linalg.matrix_power(Z,i),
                   np.outer(np.eye(2)[i^flip],np.eye(2)[i])) for i in range(2))
    t=np.arange(13)
    for c in [1/3,.5,1/sqrt(2),.92,1.]:
        a=np.arccos(c)/2
        V=np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]])
        u=projection_phase(2,rng,(read(0),V))
        w=projection_phase(2,rng,(read(1),X))
        assert max(abs(u-np.sin(t*a)**2))<1e-11
        assert max(abs(w-(t%2==0)))<1e-11
        for y in (u,w,.4*u+.35*w):
            assert abs(y[4]-y[0]-(8*c+12*c*c)*(y[2]-y[0])+16*c*(1+c)**2*y[1])<1e-10
    print('15 equality cases passed across five choices of slope.')


def shifted():
    c=1/sqrt(2)
    th=np.pi/4
    A,B=6+8*c,16+24*c
    k=4*c*(3+4*c)
    ell=16*c*c+8*c-1/(1+c)
    X=np.eye(2)[::-1]
    Z=np.diag([1,-1])
    V=np.diag(np.exp(-1j*th*np.array([1,-1])/2))
    S=np.array([0,1,-1,0])/sqrt(2)
    J=np.kron(S[:,None],np.eye(2))
    W=np.kron(np.eye(4).reshape(2,2,4).transpose(1,0,2).reshape(4,4),np.eye(2))
    for delta in [.03,.01,.001,.0001]:
        H1=np.diag(np.exp(1j*delta*np.array([1,-1])/2))
        H0=X@H1
        R=np.kron((np.eye(2)+Z)/2,H0)+np.kron((np.eye(2)-Z)/2,H1)
        R2=np.kron(np.eye(2),R)
        R1=W@R2@W
        p=[]
        for n in range(5):
            T=np.kron(np.eye(4),np.linalg.matrix_power(V,n))
            p.append(1-np.linalg.norm(J.T@R2@T@R1@J)**2/2)
            assert abs(p[-1]-(1-np.cos(n*th-delta))/2)<1e-12
        gap=p[4]-p[0]-A*(p[2]-p[0])+B*p[1]
        assert 0>gap>=ell*p[0]-k*sqrt(p[0]*p[2])
        ratio=-gap/sqrt(p[0]*p[2])
    assert abs(ratio-k)<.002
    print('Forward-only correction at offset 0.0001',format(ratio,'.4f'),'limit',format(k,'.4f'))


def short():
    # Exact outward rounding using rational endpoints.
    a=Q(70710678,100000000)
    b=Q(70710679,100000000)
    assert 2*a*a<1<2*b*b
    err=Q(1,1000)
    lower=(6+8*a)*(Q(1,2)-2*err)-(16+24*b)*((1-a)/2+err)+err
    assert lower>Q(9447,10000)
    print('Fourth escape lower, rounded down',float(int(lower*10**6)/10**6))
    n=ceil(log(800)/(2*float(err)**2))
    print('Independent shots per setting at radius 0.001, joint 99 percent',n)
    assert n==3342306


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    rng=np.random.default_rng(1486)
    for h in range(1,7):
        for _ in range(20):
            projection_phase(h,rng)
    print('120 arbitrary devices, 1560 adjoint checks, 1200 bounds passed.')
    equality(rng)
    shifted()
    short()
