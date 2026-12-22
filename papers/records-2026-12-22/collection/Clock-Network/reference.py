"""Energy-diagonal scattering check. Model data only. Python 3.12 and NumPy."""
from fractions import Fraction as F
from pathlib import Path
from math import pi, sqrt, factorial
import numpy as np


def input_interval(label):
    # Chapter 21 outward intervals for the infinite-volume packet.
    src = (Path(__file__).resolve().parents[1]/"Local-Clock"/"curvature.txt").read_text(encoding="utf8")
    row, = [r for r in src.splitlines() if r.startswith(label+" ")]
    return tuple(F(int(x),10**10) for x in row.split()[-2:])


def bounds():
    r2, r3 = F(14142,10000), F(14143,10000)
    assert r2**2 < 2 < r3**2
    nu_l, nu_h = input_interval("norm squared")
    a_l, a_h = input_interval("commutator half-angle")
    _, e_h = input_interval("energy x length")
    t_l,t_h = input_interval("tensor offset half-angle")
    s_l,s_h = input_interval("scalar offset half-angle")
    # Bounds valid for all three projection polynomials.
    u = F(80**2,80**2-1)
    assert 384*u**5+288*u**4+24*u**3 < 700
    image = F(200,3)*6*700*26*F(4,3)/80**6
    K, r = 12, F(1,16)
    assert 3*(F(22,7)/96)**2 < r*r
    tail = F(300,3)*(1+r/K)**13/(10*(K-r)**10)
    assert tail < F(2,10**10) and image+tail < F(4,100000)
    nl = nu_l - image-tail
    nh = nu_h + image+tail
    assert F(11307,10000) < nl < nh < F(11309,10000)
    assert e_h/nl < F(968,1000)
    yl = F(912,1000)
    assert (a_l-tail)/nh > yl
    assert 1-yl**2 < F(411,1000)**2
    lead = F(1,2)+F(411,1000)-4*yl
    pair = F(9,8)-yl*yl/2
    q = (lead+pair)/66
    assert lead+pair < 0 and pair > 0 and q < -F(307,10000)
    L = (8+2*F(245,100))/11
    assert F(245,100)**2 > 6
    prob = F(1,2)-q/(2*L)
    assert prob > F(513,1000)
    for count, gap in [(80000,F(6,1000)),(4000,F(4,100))]:
        x = 2*count*gap**2
        assert sum(x**k/factorial(k) for k in range(22))>200
    assert F(1,2)+r2*(t_h+tail)/(12*nh)<F(473,1000)
    assert F(1,2)+r2*(s_l-tail)/(12*nh)>F(555,1000)
    # Independent binary sign error on the sender preparation.
    assert F(7,2)-yl - F(63,100)*(3-F(411,1000)+3*yl) + pair < 0
    assert 376*34*tail*r3/(12*nl)<F(3,10**7)
    # Sixth power. Compare its three displaced transforms and bound aliases.
    shape = F(14,5)
    d_norm = 120 + F(720*64,2*1599)
    im6norm = F(200,3)*shape*d_norm*26*F(4,3)/80**6
    im6phase = 100*shape*27*720*26*F(4,3)/71**7
    assert im6norm+2*tail < image and im6phase+2*tail < F(21,10**6)
    a,b = F(31415926,10**7), F(31415927,10**7)
    rd = F(173205,10**5)
    assert rd**2 < 3
    D = 80*(a/3)**5*(rd/(2*b/3))**16*(1-(b/24)**2/6)**8
    alias = F(160*11,10*11**11)
    assert D*16800/b**6 - 376*alias > 82
    shift = (82-376*34*F(21,10**6))*r2/(12*nh)
    assert shift>F(85,10)
    assert F(85,10)/(376*34)>F(66,100000)
    assert F(3,10**7) / (376*26) < F(1,100000)
    x=2*30000000*F(32,100000)**2
    assert sum(x**k/factorial(k) for k in range(22))>200
    # Original partial-transpose vector with coherent auxiliary ports at c=1/2.
    v=F(1131,1000)
    t=F(1031,1000)
    assert nh<v and t<a_l-tail and a_h+tail<F(1032,1000)
    assert v*v-t*t<F(47,100)**2
    def low(x):return sum((-x)**j/factorial(j) for j in range(8))
    def sine(x):return sum((-1)**j*x**(2*j+1)/factorial(2*j+1) for j in range(4))
    c=F(1,2)
    h=low(v*(1-c)**2/(4*(1+c)))
    r1=low(-v*(-(1-c)**2/4+F(1,2)-2/(1+c))+(1-c)*F(47,200))
    r2=low(v*((1-c)/4+1/(1+c)))
    assert min(h,r1,r2)>0
    w=(3-2*h-2*r1*sine((3-c)*t/2)-2*r2*sine(t))/18
    assert w < -F(127,10000)
    assert (F(1,4)+2/(1-c*c))*e_h < F(32,10)
    print("Rational bounds from chapter 21 intervals, L=96 K=12")
    print("Density norm correction < 0.00004 and phase tail < 2e-10")
    print("Mean wave energy times length < 0.968; upper cap 24")
    print("Half occupancy q < -0.0307, local decision > 0.513 vs <= 0.5")
    print("Contrast > 0.63 suffices for a negative witness")
    print("Offset 3 probe T < 0.473, S > 0.555; weighted bit residual < 3e-7")
    print("Sixth power bit residual < -8.5; random setting count 30000000")
    print("Sufficient trials under first two rules: 80000 and 4000")
    print("Separate coherent ports c=1/2: q < -0.0127, mean energy times length < 3.2")


def finite_modes():
    """Direct positive-octant sum on the three-dimensional torus."""
    step = 2*pi/96
    maxi = int((12/step)**2)
    J = int(sqrt(maxi))
    j = np.arange(J+1)
    den = sqrt(2)
    x,y = np.meshgrid(j*j,j*j,indexing="ij")
    base = (2-(x==0))*(2-(y==0))
    # All expressions depend on squared components, including x^2-y^2.
    u = np.sqrt(np.arange(maxi+1))*step
    f = 50/pi**2*step**3*u**3*np.sinc(u/pi)**16*np.sinc(u/(8*pi))**8
    W = np.zeros_like(f)
    for n in range(1,53):
        W += np.sin(n*pi/6)*np.sin(u*(n/2))
    phase = np.exp(1j*1.5*u)
    nu,energy = np.zeros(4), np.zeros(4)
    zs = np.zeros((4,4),complex)
    nulls = np.zeros((4,4))
    for k in j:
        m = x+y+k*k
        ix = (m>0)&(m<=maxi)
        m = m[ix]
        D = (x[ix]-y[ix])/m/den
        Z = k*k/m
        Wt = np.array([Z+.5*D**2, (1-Z)-2*D**2, 3*D**2, 2.8*Z**3])
        weights = Wt*((2-int(k==0))*base[ix]*f[m])
        shifts = np.cos(np.asarray([0,3,6,9])*step*k)
        nu += weights.sum(axis=1)
        energy += weights @ u[m]
        zs += np.outer(weights @ phase[m],shifts)
        nulls += np.outer(weights @ W[m],shifts)
    print("Direct finite mode sum, projection norm energy theta(0) theta(3)")
    for name,n,e,z in zip("TVS6",nu,energy,zs):
        print(name,*("%.9f"%v for v in (n,e,z[0].imag,z[1].imag)))
    assert np.max(abs(nu-1.1307688077))<4e-5
    assert np.max(abs(energy[:3]-1.0943517262))<1.e-8
    assert np.max(abs(zs[:3,0].imag-1.0316390553))<3.e-10
    assert abs(zs[0,1].imag+.2598106236)<3.e-10
    assert abs(zs[2,1].imag-.5334489033)<3.e-10
    assert np.max(abs(nulls[:3] @ [0,5,128,243]))<3.e-7
    bit = nulls @ [0,5,128,243]/nu*np.sqrt(2)/12
    assert np.max(abs(bit[:3]))<3.e-7 and bit[3]<-8.5
    print("Sixth power weighted residual %.9f"%bit[3])
    return zs/nu[:,None], nu[0]


def direct(g,eps,gamma=1):
    # Two one-particle directions reproduce the Gram matrix analytically.
    a=np.array([1.,0.])
    b=np.array([g,sqrt(1-abs(g)**2)])
    fm=np.kron([1.,0.,0.],b)
    ar=(np.kron([0.,1.,0.],a)+np.kron([0.,0.,1.],b))/sqrt(2)
    HI=np.array([[1,1],[1,-1]])/sqrt(2)
    S=np.kron(HI,np.eye(3))
    branches=[]
    for t in [1,-1]:
        terms=[]
        for sign in [1,-1]:
            for i in [0,1,2]:
                U=np.eye(3)
                if i:
                    U[0,0]=U[i,i]=0
                    U[0,i],U[i,0]=1,-1
                R=np.kron(U,np.eye(2))
                m,n=R@(sign*t*fm),R@ar
                two=(np.kron(m,n)+np.kron(n,m))/sqrt(2)
                psi=np.r_[1-eps,sqrt(eps*(1-eps))*(m+n),eps*two]
                terms.append(psi)
        terms=np.array(terms)
        branches.append(terms@terms.conj().T/6)
    rho=(branches[0]*(1+gamma)+branches[1]*(1-gamma))/2
    assert abs(np.trace(rho)-1)<1.e-12
    assert np.linalg.eigvalsh(rho)[0]>-1.e-12
    rhox=S@rho@S
    pt=rhox.reshape(2,3,2,3).transpose(2,1,0,3).reshape(6,6)
    x=np.array([-1+1j,1,-1j])
    z=np.full(3,-1j/sqrt(2))
    v=np.r_[x,z]/sqrt(11/2)
    q=np.vdot(v,pt@v).real
    u,y=g.real,g.imag
    B=1+(u-abs(g)**2)/2
    lead=3.5-y-gamma*(3+u+3*y)
    q0=eps*((1-eps)*lead+eps*B)*2/33
    assert abs(q-q0)<1.e-12
    if gamma==0:
        assert np.linalg.eigvalsh(pt)[0]>-1.e-12
    yy=np.array([[0,-1j,0],[1j,0,0],[0,0,0]])
    p=.5+.5*np.trace(np.kron(np.diag([-1,1]),yy)@rho).real
    assert abs(p-(.5+sqrt(2)*eps*(1-eps)*gamma*y/3))<1.e-12
    # Verify four local product settings, each operator norm <=1.
    V=np.stack([x/2,z/sqrt(1.5)],axis=1)
    A=np.array([[0,1],[1,0]])
    C=np.array([[0,-1j],[1j,0]])
    d0,d1=8/11,3/11
    op=np.zeros((6,6),complex)
    for w,M,N in [(d0/2,np.eye(2),np.diag([1,d1/d0])),
                  (d0/2,np.diag([1,-1]),np.diag([1,-d1/d0])),
                  (sqrt(d0*d1)/2,A,A),(sqrt(d0*d1)/2,C,C)]:
        op+=w*np.kron(M,V@N@V.conj().T)
    assert np.max(abs(op-np.outer(v,v.conj()).reshape(2,3,2,3).transpose(2,1,0,3).reshape(6,6)))<1e-12
    pdec=.5-q/(2*(d0+sqrt(d0*d1)))
    return q,pdec,p


def coherent(g,v,c):
    s=sqrt(1-c*c)
    x,t=v*g.real,v*g.imag
    a=np.array([sqrt(v),0])
    b=np.array([g,sqrt(1-abs(g)**2)])*sqrt(v)
    out=[]
    for sign in (1,-1):
        z=np.r_[sign*b/2,a/s,b/s]
        for j in range(3):
            m=np.eye(3)
            if j:
                m[j,j]=m[0,0]=c
                m[0,j]=s
                m[j,0]=-s
            out.append(np.kron(m,np.eye(2))@z)
    data=np.array(out)
    rho=np.exp(data@data.conj().T-np.vdot(z,z))
    pt=rho.reshape(2,3,2,3).transpose(2,1,0,3).reshape(6,6)
    test=np.array([0,0,1,-1,1j,0])/sqrt(3)
    h=np.exp(-v*(1-c)**2/(4*(1+c)))
    r1=np.exp(v*(-(1-c)**2/4+.5-2/(1+c))+(1-c)*x/2)
    r2=np.exp(-v*((1-c)/4+1/(1+c)))
    q=(3-2*h-2*r1*np.sin((3-c)*t/2)-2*r2*np.sin(t))/18
    assert abs(q-np.vdot(test,pt@test)/6)<1.e-12
    return q


def main():
    bounds()
    a,v=finite_modes()
    for c in (0,.4,.5,.8,.99):
        for g in a[0]:
            coherent(g,v,c)
    print("Centered tensor coherent port q at c=1/2: %.9f"%coherent(a[0,0],v,.5))
    for g in a.flat:
        for eps in (.01,.125,.5,.8):
            for gamma in (0,.63,1):
                direct(g,eps,gamma)
    print("Full branch vectors agree with both formulas for 192 tests")
    print("Centered tensor e=1/2: witness, decision, sign bit")
    print(*("%.9f"%v for v in direct(a[0,0],.5)))
    print("Source sign randomized: witness, decision, sign bit")
    print(*("%.9f"%v for v in direct(a[0,0],.5,0)))
    print("Offset 3: tensor and scalar sign bit")
    print(*("%.9f"%direct(a[i,1],.5)[2] for i in (0,2)))


if __name__=="__main__":
    main()
