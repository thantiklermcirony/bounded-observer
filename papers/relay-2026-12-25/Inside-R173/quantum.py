"""Closed two-body transfer. Finite local Hamiltonians, no switching.
Run from this directory with Python -B and NumPy. Default complex precision.
"""
from math import pi,sqrt
import numpy as np

I = np.eye(2)
X = np.array([[0.,1.],[1.,0.]])
Z = np.diag([1.,-1.])
Y = np.array([[0.,-1j],[1j,0.]])
plus,minus = (I+Z)/2,(I-Z)/2
K = np.kron


def check(z,tol=2e-11):
    assert np.max(np.abs(z)) < tol


def circle():
    # Compact continuum. Each active block is diagonalized without
    # eliminating the clock. Unscaled circumference = 2*pi*radius.
    r = 1/3
    b = sqrt(1-r*r)
    for radius in (1,4,10,19):
        t = pi*radius**2
        J = int(sqrt(radius))
        labels = np.arange(-J,J+1)
        modes = len(labels)
        acc = 0.
        for j in labels:
            p = j/radius
            H = ((2+3*p*p)*np.eye(4)+(1-p*p)*K(X,I)
                 +2*p*(r*K(I+Z,Y)+b*K(Y,I)))
            e,v = np.linalg.eigh(H)
            assert e.min()>1-r*r/2-1e-10
            check(np.exp(-1j*t*2*p*p)-1)
            for s in (1,-1):
                z = spin(s)
                check(np.vdot(z,H@z)-(2+3*p*p))
                ph = (-1)**radius*np.exp(-2j*pi*s*j/3)
                out = v@(np.exp(-1j*t*e)*(v.conj().T@z))
                check(out-ph*z)
                # Diagonal time average of the velocity in the s sector.
                hs = ((2+3*p*p+2*s*r*p)*I+(1-p*p)*X+2*p*(s*r*Z+b*Y))
                vel = (6*p+2*s*r)*I-2*p*X+2*(s*r*Z+b*Y)
                es,u = np.linalg.eigh(hs)
                check(es-[1+2*p*p+2*s*r*p,3+4*p*p+2*s*r*p])
                assert abs(np.exp(-1j*t*(es[0]-es[1]))-1)<2e-11
                barv = np.dot(abs(u[1])**2,np.diag(u.conj().T@vel@u))
                check(barv-(6*p+2*s*r*(1-p*p)/(1+p*p)))
                if s==1:
                    acc += barv.real/modes
        assert acc>0
        if radius==1:
            check(acc-2*r/3)
            check(np.mean(np.exp(2j*pi*labels/3)))
    # Finite support packets with orthogonal translations. Integrate the
    # relative probability in the correct arc using Fourier orthogonality.
    print('Continuum circle. Free reference and full clock revival verified.')
    print('Occupied modes      P(correct arc)  rigorous lower bound')
    for k in (1,3,11,43):
        M = 3*k
        modes = np.arange(1-M,M)
        arc = np.dot(M-abs(modes),np.sinc(modes/3))/(3*M)
        assert 1-2*sqrt(3)/(pi*M) < arc < 1
        check(np.mean(np.exp(2j*pi*np.arange(M)/3)))
        print(f'{M:14}      {arc:.8f}      {1-2*sqrt(3)/(pi*M):.8f}')


def spin(s):
    return K([0.,1.], np.array([1.,1j*s])/sqrt(2))


def ring(n,r,twist=0.,ref=0.):
    # Order: carriage position, clock, orientation, reference position.
    # A unit shift to the right has eigenvalue exp(-ik).
    shift = np.roll(np.eye(n),1,axis=0)
    ident = np.eye(n)
    step = np.exp(-1j*twist)*shift
    cosine = (step+step.conj().T)/2
    sine = (step.conj().T-step)/(2j)
    h = (K(4*ident-2*cosine,np.eye(4))+K(cosine,K(X,I))
         + K(sine,2*r*K(plus,Y)+sqrt(1-r*r)*K(Y,I)))
    v = K(ident,K(minus,I))+K(step,K(plus,plus))+K(step.conj().T,K(plus,minus))
    check(v@v.conj().T-np.eye(4*n))
    b = np.exp(-1j*ref)*shift
    return K(v@h@v.conj().T,ident)+K(np.eye(4*n),2*ident-b-b.conj().T)


def wave(n,k):
    return np.exp(1j*k*np.arange(n))/sqrt(n)


def prep(n,s):
    # Uniform superposition of three opposite-momentum pairs.
    a = spin(s)
    return sum(K(K(wave(n,k),a),wave(n,-k)) for k in (0.,pi/3,-pi/3))/sqrt(3)


def relative(z,n):
    p = np.sum(np.abs(z.reshape(n,4,n))**2,axis=1)
    return np.array([sum(p[(x+k)%n,x] for x in range(n)) for k in range(n)])


def commutant(r):
    # An on-site matrix commuting with all momentum blocks has 16 unknowns.
    mats=[]
    for k in 2*pi*np.arange(7)/7:
        c,u = np.cos(k),np.sin(k)
        h = (4-2*c)*np.eye(4)+c*K(X,I)+u*(2*r*K(plus,Y)+sqrt(1-r*r)*K(Y,I))
        v = K(minus,I)+K(plus,np.diag([np.exp(-1j*k),np.exp(1j*k)]))
        a = v@h@v.conj().T
        mats.append(K(a,np.eye(4))-K(np.eye(4),a.T))
    assert np.linalg.matrix_rank(np.vstack(mats),tol=1e-9)==15


def exact():
    n = 6
    r = 4/(3*sqrt(3))
    commutant(r)
    H = ring(n,r)
    check(H.imag)
    check(H-H.T)
    e,v = np.linalg.eigh(H.real)
    assert e.min()>=1-r-1e-10 and e.max()<=11+r+1e-10
    move = np.roll(np.eye(n),1,axis=0)
    a = K(K(move,np.eye(4)),np.eye(n))
    b = K(K(np.eye(n),np.eye(4)),move)
    check((a@b)@H-H@(a@b))
    # Exact differentiation of a degree-three trigonometric polynomial.
    angles = np.arange(7)*2*pi/7
    def derivative(first):
        return sum(-2*sum(j*np.sin(-j*q) for j in (1,2,3))*
                   (ring(n,r,twist=q) if first else ring(n,r,ref=q))
                   for q in angles)/7
    ja,jb = derivative(True),derivative(False)
    check(ja+ja.conj())
    check(jb+jb.conj())
    check(ja-ja.conj().T)
    check(jb-jb.conj().T)
    check(prep(n,1).conj()-prep(n,-1))
    done = []
    for s in (1,-1):
        z = prep(n,s)
        check((a@b)@z-z)
        check(np.linalg.norm(z)-1)
        check(np.vdot(z,H@z)-10/3)
        coeff = v.T@z
        for t in (0.,.16,.42,pi/4,pi/2,2.33,pi):
            w = v@(np.exp(-1j*t*e)*coeff)
            check(np.vdot(w,H@w)-10/3)
            check(np.vdot(w,ja@w)-(s*r*2/3*(1-np.cos(2*t))
                                    +sqrt(1-r*r)*np.sin(2*t)))
            check(np.vdot(w,jb@w))
            up = K(K(np.eye(n),K(plus,I)),np.eye(n))
            check(np.vdot(w,up@w)-(1-r*r/2)*np.sin(t)**2)
        target = -(a if s==1 else a.T)@(a if s==1 else a.T)@z
        check(w-target)
        done.append(w)
        check(np.vdot(z,w))
        p0 = relative(z,n)
        check(p0-np.array([9,4,0,1,0,4])/18)
        check(relative(w,n)-np.roll(p0,2*s))
        # Remove the orientation-dependent term. All other settings identical.
        e0,v0 = np.linalg.eigh(ring(n,0.).real)
        check(v0@(np.exp(-1j*pi*e0)*(v0.T@z))+z)
    check(np.vdot(done[0],done[1]))
    for eta2 in np.linspace(0,2,101):
        # Coherent admixture of the opposite orientation. Error measured
        # against complete restoration of the spin and a right translation.
        p = eta2/2
        z = sqrt(1-p)*prep(n,1)+sqrt(p)*prep(n,-1)
        w = v@(np.exp(-1j*pi*e)*(v.T@z))
        c = abs(np.vdot(z,z.conj()))
        check(c-2*sqrt(p*(1-p)))
        check(abs(np.vdot(a@a@z,w))-(1-p))
        assert c*sqrt(2)<=2*sqrt(eta2)+1e-10
    tv = .5*np.sum(abs(relative(done[0],n)-relative(done[1],n)))
    check(tv-2/3)
    print('Six cells, two bodies, two internal bits, dimension 144.')
    print('Real symmetric H. Total translation +1. On-site commutant dimension 1.')
    print('Rest at both endpoints, with opposite translations by two cells.')
    print(f'Current integrals +-{pi*r*2/3:.8f}. Position total variation {tv:.8f}.')
    print('Joint relative packet projections separate all three shapes perfectly.')
    print('Restoration bound checked for 101 superpositions of directions.')
    print('At zero orientation coupling the shape returns without displacement.')


def window(z,m,n):
    # Exact window sum via the mode autocorrelation. No large position grid.
    M = len(z)
    q = np.arange(1-M,M)/n
    kernel = (m-1)*np.sinc((m-1)*q)/np.sinc(q)
    return np.real(np.dot(np.correlate(z,z,mode='full'),kernel))/(n*M)


def scalable(L):
    # Uniform compact momentum support. Evolution at integer cycles is scalar
    # on each chosen orientation and restores all clock components exactly.
    cycles = L**4
    m = 2*cycles
    M = 10*L+1
    n = 2*L**3*M
    k = 2*pi*np.arange(-5*L,5*L+1)/n
    kap = pi/(2*L**3)
    assert max(abs(k))<kap
    for delta in (m,2*m):
        check(np.mean(np.exp(1j*delta*k)))
    eps = 2*pi*cycles*kap**2+m*kap**3/6
    tail = n/(2*M*(m/2-1))
    for s in (1,-1):
        rem = 8*pi*cycles*np.sin(k/2)**2+s*m*(np.sin(k)-k)
        z = np.exp(-1j*rem)
        err = np.linalg.norm(z-1)/sqrt(M)
        assert err<=eps
        p = window(z,m,n)
        assert 1-tail-eps<=p<=1+1e-11
        wrong = window(z*np.exp(-2j*s*m*k),m,n)
        assert 0<=wrong<=tail+eps
        assert window(np.ones(M),m,n) >= 1-tail
    print(f'{L:3} {cycles:11} {n:12} {err:12.8f} {eps:12.8f} {p:11.8f} {1-tail-eps:11.8f}')


def budget(d,r,m,z):
    # Root count upper bound for shifts m at spectral budget z = T W/(2 pi).
    b = r*d
    return (int(z+abs(m))+1)*(d+2*(d+1)*b*(b+2))


if __name__=='__main__':
    circle()
    exact()
    print('Macroscopic test, using only active Fourier components.')
    print('  L      cycles        cells   norm error  error bound   P(correct) guaranteed')
    for L in (8,16,32,64,128):
        scalable(L)
    print('Example uniform cap on occupied momenta for D=4, R=3, m=2,')
    print('T=pi and W<=12 is',budget(4,3,2,6))
    print('PASS')
