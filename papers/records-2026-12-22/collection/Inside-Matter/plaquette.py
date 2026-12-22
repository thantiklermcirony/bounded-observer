"""A three-circuit singlet test. Only the numerical quadrature needs NumPy."""
from fractions import Fraction as F
from math import factorial, sqrt, pi
from collections import Counter
import numpy as np


def data(r, s, t):
    return (r, r*r, r*r*r, s, r*s, t)


def score(m):
    r, rr, rrr, s, rs, t = m
    d = 2*t + 81*rrr - 81*rr + 24*r - 2 + 3*s - 27*rs
    q = 1 + 3*r - 9*rr + 5*rrr
    w = q-2*d
    # Three schedules, fixed weights on recorded success prefixes.
    a = -5*(1-r) + 40*(r-rr) - 113*(rr-rrr) + 44*rrr
    b = 6*(s-rs) - 48*rs
    c = 4*t
    assert abs(w+a+b+c) < 2e-12
    return w, q


def close(a,b):
    assert max(abs(float(x-y)) for x,y in zip(a,b,strict=True)) < 2e-11


def power_traces(phases):
    z = np.asarray(phases)
    return [abs(np.mean(z**k,axis=0))**2 for k in (1,2,3)]


def quadrature(n, order):
    u = np.exp(2j*pi*np.arange(order)/order)
    if n==2:
        z = np.stack([u,u.conj()])
    else:
        x,y = np.meshgrid(u,u)
        z = np.stack([x,y,(x*y).conj()])
    measure = np.ones(z[0].shape)/factorial(n)
    for j in range(n):
        for k in range(j):
            measure *= abs(z[j]-z[k])**2
    assert abs(measure.mean()-1)<2.e-14
    v = z.mean(axis=0).real
    r,s,t = power_traces(z)
    records = data(r,s,t)
    a = np.mean(z,axis=0)
    b = np.mean(z*z,axis=0)
    fail = abs(b-a*a)**2
    signed = 1+4*r-8*r*r+3*s-5*fail
    assert np.max((5-2*n)*signed)<1.e-12
    expected = -(1-r)**2 if n==2 else 1-abs(2*a*a-b)**2
    assert np.max(abs(signed-expected))<2.e-12
    spread = (1-r)**2*(1+5*r)

    def integrate(beta):
        weights = np.exp(beta*(v-1))*measure
        weights /= weights.sum()
        m = tuple(float(np.sum(weights*x)) for x in records)
        w,q = score(m)
        close([q,w], [float(np.sum(weights*spread)), (2*n-5)*q])
        return (*m,float(np.sum(weights*fail)),float(np.sum(weights*signed)))
    return integrate


# Laurent coefficient engine for Haar averages, independent of quadrature.
# SU(2) uses a dummy second exponent which is identically zero.
def shift(u,v):
    return u[0]+v[0],u[1]+v[1]


def neg(u):
    return -u[0],-u[1]


def mult(p,q):
    out = Counter()
    for u,c in p.items():
        for v,d in q.items():
            out[shift(u,v)] += c*d
    return {k:v for k,v in out.items() if v}


O = (0,0)
one = {O:1}


def polynomials(n):
    z = [(1,0),(-1,0)] if n==2 else [(1,0),(0,1),(-1,-1)]
    W = one
    for j in range(n):
        for k in range(j):
            d = shift(z[j], neg(z[k]))
            W = mult(W, {O:2, d:-1, neg(d):-1})
    assert W[O]==factorial(n)
    H = Counter(z+[neg(x) for x in z])
    def square(k):
        return Counter((k*(u[0]-v[0]),k*(u[1]-v[1])) for u in z for v in z)
    return W,H,square(1),square(2),square(3)


def haar(n):
    W,_,R,S,T = polynomials(n)
    polys = [(R,1),(mult(R,R),2),(mult(R,mult(R,R)),3),(S,1),(mult(R,S),2),(T,1)]
    return tuple(F(mult(W,p)[O],n**(2*k)*factorial(n)) for p,k in polys)


def bracket(x,y,K=36):
    # Prove a crossing of E[r] = 1/4 for SU(3) with exact fractions.
    W,H,R,_,_ = polynomials(3)
    poly = dict(R)
    for k in poly:
        poly[k] *= 4
    poly[O]-=9
    J = mult(W,poly)
    powers = one
    coeff = []
    for k in range(K+1):
        coeff.append(F(sum(v*powers.get(neg(z),0) for z,v in J.items()),
                       36*factorial(3)*factorial(k)*6**k))
        if k<K:
            powers = mult(powers,H)
    for sign,beta in [(-1,x),(1,y)]:
        p = sum(v*beta**k for k,v in enumerate(coeff))
        assert 2*beta <= K+2
        bound = 2*beta**(K+1)/factorial(K+1)
        assert sign*p>bound
        print('SU(3) beta',beta,'numerator %.9g tail < %.4g'%(float(p),float(bound)))


def demos():
    a = (1+sqrt(6))/5
    def z(t):
        return t+1j*sqrt(1-t*t)
    b = (3*a-1)/2
    first = power_traces([z(a),z(a).conjugate()])
    second = power_traces([1,z(b),z(b).conjugate()])
    close(first[:2],second[:2])
    assert abs(first[2]-second[2])>0.4
    print('Matched first and second winding returns')
    for n,(r,s,t) in [(2,first),(3,second)]:
        w,q = score(data(r,s,t))
        print('SU(%d) r %.9f s %.9f t %.9f score %.9f'%(n,r,s,t,w))
        close([w],[(2*n-5)*q])
    # A whole-pair singlet under another nontrivial factor can be blind.
    weak = np.array([1j,-1j])
    for A in (np.exp(2j*pi*np.arange(3)/3),np.exp(1j*pi*np.array([1,-1])/4)):
        whole = power_traces(np.kron(A,weak))
        close(whole,[0]*3)
    print('Mixed full-pair projection: both triples vanish')
    h = haar(2)
    print('SU(2) Haar, independent field redraw between completed blocks:',score(data(h[0],h[3],h[5]))[0])
    assert score(data(h[0],h[3],h[5]))[0]>0


def verify_identity(n):
    # Coefficient-wise identity of Laurent polynomials on the full torus.
    _,_,R,S,T = polynomials(n)
    r,s,t = [{k:F(v,n*n) for k,v in p.items()} for p in (R,S,T)]
    rr,rs = mult(r,r),mult(r,s)
    rrr = mult(rr,r)
    for z in set().union(r,s,t,rr,rs,rrr,one):
        m = tuple(p.get(z,0) for p in (r,rr,rrr,s,rs,t))
        def mscore(c,m):
            x,y,z,s,v,t=m
            D=2*t+81*z-81*y+24*x-2*c+3*s-27*v
            Q=c+3*x-9*y+5*z
            return Q-2*D,Q
        w,q=mscore(one.get(z,0),m)
        assert w==(2*n-5)*q


def electric(n):
    # Weyl norm of amplitude after a matched electric delay.
    z = np.exp(2j*pi*np.arange(32)/32)
    if n==2:
        U = np.stack([z,z.conj()])
    else:
        x,y = np.meshgrid(z,z)
        U = np.stack([x,y,(x*y).conj()])
    h = np.ones(U[0].shape)/factorial(n)
    for j in range(n):
        for k in range(j):
            h *= abs(U[j]-U[k])**2
    f = np.sum(U,axis=0)
    g = np.sum(U**2,axis=0)
    sym,anti = (f*f+g)/2,(f*f-g)/2
    assert abs(np.mean(h*abs(f)**2*sym*anti.conj())-1)<1.e-12
    r,rr,m0,s,p0,t = haar(n)
    print('Delay: SU(%d) phase/pi P111 P21 naive_score'%n)
    for phase in (0,0.2,0.5,1):
        a = np.exp(-1j*phase*pi)*sym
        m = float(np.mean(h*abs(f*(a+anti)/n**3)**2))
        p = float(np.mean(h*abs(f*(a-anti)/n**2)**2))
        u = 2*(1-np.cos(phase*pi))
        close([m,p],[m0-u/n**6,p0+u/n**4])
        val = score((r,rr,m,s,p,t))[0]
        print('%.2f %.9f %.9f %.9f'%(phase,m,p,val))
        if phase>0:
            close([(p-p0)/(m0-m)],[n*n])
        if phase==1 and n==2:
            assert val>0
    print('ratio from variation',n*n)


def projector():
    # Test complete measurement histories in a rotated matrix basis.
    print('Two turns using the actual singlet and complement projectors')
    a=(1+sqrt(6))/5
    for n in (2,3):
        c=a if n==2 else (3*a-1)/2
        z=c+1j*sqrt(1-c*c)
        D=np.diag([z,z.conjugate()]+[1]*(n-2))
        U=np.exp(2j*pi/n*np.outer(np.arange(n),np.arange(n)))/sqrt(n)
        g=U@D@U.conj().T
        omega=np.eye(n).ravel()/sqrt(n)
        P=np.outer(omega,omega)
        out=np.kron(g,np.eye(n))
        first=out@omega
        projs=[np.eye(n*n)-P,P]
        p=np.array([[np.linalg.norm(L@out@K@first)**2 for L in projs] for K in projs])
        s=np.linalg.norm(P@out@first)**2
        T=np.sum(p*np.array([[1,-4],[5,-3]]))+3*s
        b=np.trace(g@g)/n
        close([s,p.sum(),p[1].sum(),p[1,1],p[0,1]],[abs(b)**2,1,a*a,a**4,abs(b-a*a)**2])
        assert (2*n-5)*T>0
        print('SU(%d) s %.9f f %.9f two_score %.9f'%(n,s,p[0,1],T))


def main():
    for n in (2,3):
        verify_identity(n)
        exact = haar(n)
        print('SU(%d) Haar r r^2 r^3 s rs t, W, Q'%n)
        print(*exact,*score(exact))
        assert score(exact)[0] == (2*n-5)*score(exact)[1]
        f,g = quadrature(n,96),quadrature(n,192)
        close(exact,g(0)[:6])
        close(g(0)[6:], [F(5,8),-F(5,8)] if n==2 else [F(20,81),F(55,81)])
        print('beta mean_r mean_s mean_t mean_f two_score three_score Q')
        for beta in (0,1,4,8,16,32,64):
            m = g(beta)
            close(f(beta),m)
            w,q = score(m[:6])
            close([1+4*m[0]-8*m[1]+3*m[3]-5*m[6]], [m[7]])
            print(beta,'%.9f %.9f %.9f %.9f %.9f %.9f %.9f'%(m[0],m[3],m[5],m[6],m[7],w,q))
    f = quadrature(3,80)
    low,high=0.,8.
    assert f(low)[0]<.25<f(high)[0]
    for _ in range(48):
        x = (low+high)/2
        if f(x)[0]<.25:
            low = x
        else:
            high = x
    print('SU(3) matching root from quadrature %.10f'%x)
    # Bound rounded endpoints rather than relying on the floating root.
    k=int(x*10**6)
    bracket(F(k,10**6),F(k+1,10**6))
    demos()
    projector()
    electric(2)
    electric(3)
    print('PASS Haar, Wilson bracket, moment identity and scope checks')


if __name__=='__main__':
    main()

