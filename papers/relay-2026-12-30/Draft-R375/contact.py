"""R375. Count-changing comparisons. Python and NumPy, no data files."""
import os
for key in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):
    os.environ[key] = "1"
from itertools import combinations
from math import cos, sin, sqrt, pi, factorial, log10
import numpy as np

rng = np.random.default_rng(375)
d, h, g, L = 3, .8, .9, 1.7
sigma = np.diag([.55,.30,.15])
I = np.eye(d)
sets = [list(combinations(range(5),k)) for k in range(5)]


def check(x,y,tol=5e-10):
    assert np.max(np.abs(np.asarray(x)-y)) < tol


def random_matrix(n):
    return rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))


def hermitian(n):
    x=random_matrix(n)
    z=x+x.conj().T
    return z*(h/np.linalg.norm(z,2))


def propagator(H):
    lam,U=np.linalg.eigh(H)
    def act(t):
        # Stable small-angle form of the full matrix exponential.
        return np.eye(len(H))+(U*np.expm1(-1j*t*lam))@U.conj().T
    return act


def block(H,i,j):
    return H[d*i:d*i+d,d*j:d*j+d]


V=np.linalg.qr(random_matrix(d))[0]
H=[hermitian(d*len(s)) for s in sets]
U=[propagator(x) for x in H]
D=[block(x,0,0)-block(x,1,1) for x in H[1:]]
powers=[np.linalg.matrix_power(V,k) for k in range(5)]
Y=[powers[k].conj().T@D[k-1]@powers[k] for k in range(1,5)]


def contact(k,T):
    # Last of the five sites is the receiver of a particle from the spare.
    a,b=sets[k],sets[k+1]
    J=np.zeros((len(b),len(a)))
    for i,s in enumerate(a):
        if 4 not in s:
            J[b.index(s+(4,)),i]=1
    C=np.kron(J,T)
    K=np.block([[H[k],C.conj().T],[C,H[k+1]]])
    assert np.linalg.norm(K,2) <= L+1e-10
    target=len(a)+b.index(a[0]+(4,))
    F=propagator(K)
    def pulse(t):
        P=F(t)
        return block(P,target,0),block(P,0,target)
    return pulse


def probability(A):
    return np.trace(A@sigma@A.conj().T).real


def nodes(m,b):
    for j in range(m):
        a=(2*j+1)*pi/(4*m)
        yield b*sin(a)**2, (-1)**j*cos(a)/(m*sin(a))


def modulus(T):
    # Unconditional forward and forward-then-back probabilities, no hidden reset.
    F=contact(1,T)
    a=b=0.
    for t,w in nodes(16,.5):
        f,r=F(t)
        a+=w*probability(f)/t**2
        b+=w*probability(r@f)/t**4
    E=T.conj().T@T
    check(a,np.trace(sigma@E).real)
    check(b,np.trace(sigma@E@E).real)
    print('  mean %.6f  second %.6f  variance %.6f'%(a,b,abs(b-a*a)))


contacts=[contact(k,g*V) for k in range(4)]


def product(mats):
    A=I
    for m in mats:
        A=m@A
    return A


def ramsey(P, x):
    # Average signed branch with a fresh +/- X sign and Y read.
    B=np.kron(np.array([[0.,.5],[.5,0.]]),x)
    M=P[:2*d,:2*d]
    Q=M@B@M.conj().T
    return 1j*(block(Q,0,1)-block(Q,1,0))


def readings(k,l,t,pulses,probe):
    # Charge zero is the reference, k <= l. All transfers are heralded.
    a=product(pulses[:k])
    b=product(pulses[k:l])
    P,Q=probe[k],probe[l]
    x=ramsey(P,a@sigma@a.conj().T)
    signed=np.trace(ramsey(Q,b@x@b.conj().T)).real
    dark=[]
    for c in (0,1):
        arm0=block(Q,c,c)@b@block(P,0,0)@a
        arm1=block(Q,1-c,1-c)@b@block(P,1,1)@a
        dark.append(probability((arm0-arm1)/2))
    return np.array([signed,dark[0]-dark[1]]),dark


def recover():
    trial=[]
    m,b=16,.5
    for t,w in nodes(m,b):
        trial.append((t,w,[F(t)[0] for F in contacts],[F(t) for F in U]))
    target=np.array([[np.trace(sigma@x@y).real for y in Y] for x in Y])
    assert np.linalg.eigvalsh(target)[0]>1e-6
    print('Transported Gram matrix, weighted by the nontracial launch:')
    for row in target:
        print(' ', ' '.join('% .6f'%x for x in row))
    err=np.zeros(2)
    for l in range(1,5):
        for k in range(1,l+1):
            est=np.zeros(2)
            for t,w,pulses,probe in trial:
                data,dark=readings(k,l,t,pulses,probe)
                assert max(dark)<=4*h*h*L**(2*l)*t**(2*l+2)
                est+=w*data/(g**(2*l)*t**(2*l+2))
            check(est,target[k-1,l-1])
            err=np.maximum(err,abs(est-target[k-1,l-1]))
    print('All ten entries, signed and dark numerically agree within 5e-10.')
    s=4
    R=2*s*L+4*h
    C=4*h*h*(L/g)**(2*s)
    bias=2*C*(R*b/4)**m/factorial(m)
    print('Analytic bias bounds, four transfers: signed %.3g, dark %.3g.'%(bias,2*bias))
    t,w,pulses,probe=trial[0]
    data,dark=readings(1,4,t,pulses,probe)
    print('Earliest node t=%.7f, two dark probabilities %.3e and %.3e.'%
          (t,dark[0],dark[1]))
    B=sum(abs(w)/t**(s+1) for t,w,pulses,probe in trial)
    var=16*h*h*L**(2*s)*B**2/g**(4*s)
    print('Dark estimator variance bound %.3g. Group size for radius .05: 10^%.2f.'%
          (var,log10(4*var/.05**2)))
    # Verify the same Gram with fully resonant, ideal isolated contacts.
    for k in range(1,5):
        for l in range(k,5):
            est=sum(w*readings(k,l,t,[-1j*V]*4,probe)[0]/t**2
                    for t,w,pulses,probe in trial)
            check(est,target[k-1,l-1])
    print('Isolated full-transfer pulses recover the same ten entries.')


def practical():
    # Two-dimensional apparatus. Unknown quarter turn and four identical
    # physical contrasts. The four transported directions cycle.
    I2=np.eye(2)
    X=np.array([[0.,1],[1,0]])
    Z=np.diag([1.,-1.])
    W=np.array([[1.,-1.],[1.,1.]])/sqrt(2)
    link=np.block([[0*I2,W.T],[W,0*I2]])
    check(propagator(link)(pi/2)[2:,:2],-1j*W)
    axis=[np.linalg.matrix_power(W,-k)@Z@np.linalg.matrix_power(W,k)
          for k in range(1,5)]
    check(axis[0],-X)
    print('Isolated pulse illustration, quarter turn, diagonal +/-Z probes.')
    for k,A in enumerate(axis):
        row=[]
        for l,B in enumerate(axis):
            C=np.trace(A@B).real/2
            for sign in (-1,1):
                a=(I2-1j*sign*B)@(I2-1j*A)/2
                b=(I2+1j*sign*B)@(I2+1j*A)/2
                P=(a-b).conj().T@(a-b)/4
                check(P,(1+sign*C)*I2/2)
            row.append(int(round(C)))
        print(' ',row)
    # A single contact time can fold unequal singular values together.
    f=np.sin(np.array([1.,3.])*pi/2)**2
    check(f,np.ones(2))
    print('Alias retained: singular values 1 and 3 both fully transfer at pi/2.')
    assert abs(sin(pi*sqrt(2)/2)**2-sin(3*pi*sqrt(2)/2)**2) > .1
    print('Those two singular values separate at sqrt(2)*pi/2.')


if __name__=='__main__':
    print('Forward / forward-back. Equal then unequal singular values:')
    modulus(g*V)
    modulus(V@np.diag([.9,.7,.4]))
    recover()
    practical()
    print('All checks passed.')
