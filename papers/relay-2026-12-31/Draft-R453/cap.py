"""R453. Test the cap as a channel and as a marked instrument on entangled inputs.

Python 3.11. NumPy and SciPy. The Cauchy discretization estimate is analytic.
The separate time integrals, matrix arithmetic and eigenvalue tests are numerical.
"""
import os
for name in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[name] = "1"

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.linalg import expm
from math import factorial, pi, exp


def check(ok):
    if not ok:
        raise ArithmeticError("Cap comparison failed")


def proj(x):
    return np.outer(x,x.conj())


def positive(A):
    return np.maximum(0.,np.linalg.eigvalsh(A)).sum()


def cauchy(X, n):
    # Grid variable (1+|x|)^(1/3). Integrate the piecewise-linear interpolant
    # against the Cauchy density exactly, putting both omitted tails at zero.
    x = (1+np.linspace(0.,(1+X)**(1/3)-1,n+1))**3-1
    a,b = x[:-1],x[1:]
    width = b-a
    mass = np.arctan(width/(1+a*b))/pi
    first = np.log1p(width*(b+a)/(1+a*a))/(2*pi)
    right = (first-a*mass)/width
    left = mass-right
    w = np.r_[left,0.] + np.r_[0.,right]
    tail = 2*np.arctan(1./X)/pi
    nodes = np.r_[-x[:0:-1],x]
    w = np.r_[w[:0:-1],w]
    w[n] = 2*w[n]+tail
    check(min(w)>0 and abs(w.sum()-1)<5e-13)
    return nodes,w,tail,2*mass @ (width**2)


class Offset:
    def __init__(self,B,S,X=16384,n=16384):
        xs,self.w,tail,h2=cauchy(X,n)
        R=np.linalg.eigvalsh(S)[-1]
        # Duhamel gives ||U'|| <= R/2 and ||U''|| <= (R/2)^2, s <= 1.
        # For any event on a purified state |p''| <= R^2. Linear interpolation
        # error is bounded by max|p''| times squared panel length divided by 8.
        self.amp_bound=2*tail+R**2*h2/32
        self.event_bound=tail+R**2*h2/8
        self.val,V=np.linalg.eigh(B[None]+xs[:,None,None]*S[None]/2)
        self.vec=np.einsum("xij,xkj->xjik",V,V.conj()).reshape(len(xs),2,4)

    def average(self,t):
        U=np.einsum("xj,xji->xi",np.exp(-1j*t*self.val),self.vec)
        check(np.linalg.norm(U[0].reshape(2,2).conj().T@U[0].reshape(2,2)-np.eye(2))<1e-10)
        weighted=self.w[:,None]*U
        return weighted.sum(axis=0),weighted.T @ U.conj()


def master(B,S,jumps,phi,k):
    # Column of count-resolved unnormalized densities via one block exponential.
    # Last block collects all paths with >k jumps. The spectator is explicit.
    A=np.kron(-1j*B-S/2,np.eye(2))
    G=np.kron(A,np.eye(4))+np.kron(np.eye(4),A.conj())
    Ks=[np.kron(L,np.eye(2)) for L in jumps]
    J=sum(np.kron(L,L.conj()) for L in Ks)
    count=np.diag(np.ones(k+1),-1)
    count[-1,-1]=1
    T=np.kron(np.eye(k+2),G)+np.kron(count,J)
    launch=np.zeros(T.shape[0],complex)
    launch[:16]=proj(phi.ravel()).ravel()
    rho=(expm(T)@launch).reshape(k+2,4,4)
    check(np.linalg.eigvalsh(rho).min()>-2e-12)
    check(abs(np.trace(rho,axis1=1,axis2=2).sum()-1)<2e-12)
    return rho


def instrument():
    # The maximizing launch for this centered list is |1>. A maximally
    # entangled alternative probes complete positivity on a spectator.
    R=2.4
    jumps=[np.array([[0,np.sqrt(R)],[0,0]]),np.array([[0,0],[.5,0]])]
    S=sum(L.T@L for L in jumps)
    B=np.array([[.36,.73-.29j],[.73+.29j,-.36]])
    phi=np.eye(2)/np.sqrt(2)
    check(np.linalg.norm(B@S-S@B,2)>1.)
    A=-1j*B-S/2
    cap=Offset(B,S)
    print("Noncommuting qubit example. Rate %.2f. Spectator qubit. Two jump labels." % R)
    print("Offset nodes %d, analytic discretization errors below %.7f amplitude, %.7f event." %
          (len(cap.w),cap.amp_bound+1e-7,cap.event_bound+1e-7))
    x,w=leggauss(20)
    x,w=(x+1)/2,w/2
    tnodes=list(zip(x,w))
    cache={}
    worst=0.
    common=[]
    naive=[]
    # For each suffix form the Choi matrix of the unitary channel mixture.
    # Subtract either the exact no-further-jump term or its finite-grid mean.
    for t in np.r_[0.,x]:
        s=1.-t
        bar,U=cap.average(s)
        N=expm(A*s).ravel()
        free=expm(-1j*B*s).ravel()
        err=np.linalg.norm((bar-N).reshape(2,2),2)
        worst=max(worst,err)
        check(err<cap.amp_bound+2e-11)
        check(np.linalg.eigvalsh(U-proj(bar)).min()>-2e-11)
        residual=U-proj(N)
        wrong=proj(free)-proj(N)
        common.append(np.linalg.eigvalsh(residual).min())
        naive.append(np.linalg.eigvalsh(wrong).min())
        check(common[-1]>=-4*cap.amp_bound-2e-11)
        check(naive[-1]<-1e-8)
        cache[t]=(N,residual,wrong)
    print("21 suffixes. Largest observed amplitude error %.7f." % worst)
    print("Finite mean Choi covariance positive to 2e-11 in every case.")
    print("Most negative naive Choi residual eigenvalue %.7f." % min(naive))
    print("k   Poisson bound   true tail    grid TV    naive TV   naive negative mass")
    for k in (0,1,2):
        truth=master(B,S,jumps,phi,k)
        tail=np.trace(truth[-1]).real
        limit=1-exp(-R)*sum(R**i/factorial(i) for i in range(k+1))
        check(tail<=limit+1e-12)
        exact=np.zeros((4,4),complex)
        excess=np.zeros(2)
        deficit=np.zeros(2)
        for t,weight in (tnodes if k else [(0.,1.)]):
            N,changed,wrong=cache[t]
            if k==0:
                paths=[(phi,weight)]
            if k==1:
                paths=[(J@expm(A*t)@phi,weight) for J in jumps]
            if k==2:
                paths=[(K@expm(A*(t-y*t))@J@expm(A*y*t)@phi,weight*t*z)
                       for y,z in tnodes for J in jumps for K in jumps]
            for v,mass in paths:
                # Conditional on this exact ordered prefix and its labels,
                # vec(U v)=(I tensor v^T) vec(U) in row-major coordinates.
                E=np.kron(np.eye(2),v.T)
                exact+=mass*proj(E@N)
                for j,H in enumerate((changed,wrong)):
                    D=E@H@E.conj().T
                    excess[j]+=mass*positive(D)
                    deficit[j]+=mass*positive(-D)
        # Optimal binary gap on the entire marked instrument equals positive
        # mass at k. All omitted counts >k contribute only negative mass.
        check(np.linalg.norm(exact-truth[k])<5e-12)
        check(max(abs(excess-deficit-tail))<5e-11)
        check(abs(excess[0]-tail)<cap.event_bound+5e-11)
        check(excess[1]>tail+1e-6)
        print(f"{k:d}    {limit:.7f}     {tail:.7f}   {excess[0]:.7f}   {excess[1]:.7f}      {deficit[1]:.7f}")


def counterexample():
    # Cap 0. The no-jump vector stays parallel to psi while the unitary
    # rotates it by pi/2. Test the joint event no mark and final free ray.
    R=2*pi
    B=pi/2*np.array([[0,-1j],[1j,0]])
    S=np.diag([0.,R])
    psi=np.array([1.,1.])/np.sqrt(2.)
    N=expm(-1j*B-S/2)
    y=expm(-1j*B)@psi
    check(np.linalg.norm(N@psi-exp(-pi/2)*psi)<1e-12)
    actual=abs(np.vdot(y,N@psi))**2
    free=abs(np.vdot(y,y))**2
    check(actual<1e-24 and free>1-1e-12)
    check(free-actual>1-exp(-R))
    print("Exact cap-zero witness. No mark and final free ray.")
    print("True %.7f. Naive %.7f. Gap %.7f exceeds Poisson bound %.7f." %
          (actual,free,free-actual,1-exp(-R)))


def clock_violation():
    """A lab-only failure of the Poisson bound for the naive rule at k=1,2.

    The port has k initial stages, two active levels, and an absorbing sink.
    A jump of rate R moves each stage to the next. The last stage jumps into
    psi. The active upper level jumps into the sink at rate R. Each jump
    operator is sqrt(R) times a rank-one transition, and they have zero
    expectation at the first stage. Thus S has top eigenvalue R there and
    already uses the optimizing centering. A clock runs in the stages and
    freezes after the k-th jump. There are no intermediate measurements.

    The final effect vanishes outside the active sector. Write the active
    state in the Y eigenbasis, rephased so psi has equal positive components.
    The clock has initial phases exp(2 i j omega), energies 2 j omega. When
    the last jump occurs at 1-s the clock amplitudes are exp(2 i j omega s).
    Accept the two unpaired endpoints and the symmetric vector of each pair
    (j,minus),(j+1,plus). This fixed projection accepts the free orbit for
    every s, including when the jump time is unknown to the observer.
    """
    R=10.
    omega=1.5
    d=16
    B=omega*np.array([[0,-1j],[1j,0]])
    S=np.diag([0.,R])
    psi=np.array([1.,3.])/np.sqrt(10.)
    Y=np.array([[1.,1.],[1j,-1j]])/np.sqrt(2.)
    phases=Y.conj().T@psi
    Y*=phases/abs(phases)
    check(np.linalg.norm((-1j*B-S/2)@psi+4.5*psi)<1e-13)
    P=np.zeros((2*d,2*d))
    P[0,0]=P[-1,-1]=1.
    for j in range(d-1):
        P[2*j+1:2*j+3,2*j+1:2*j+3]=.5
    check(np.linalg.norm(P@P-P)<1e-14)
    def event(s,z):
        clock=np.exp(2j*omega*s*np.arange(d))/np.sqrt(d)
        joint=np.kron(clock,Y.conj().T@z)
        return np.vdot(joint,P@joint).real
    print("Lab-only counterexample. Rate 10, 16-level clock, one fixed projection.")
    print("k   true event   naive event    difference    Poisson bound   excess")
    # Unconditional k-th arrival density R^k (1-s)^(k-1) exp(-R(1-s))/(k-1)!.
    # True no-further-jump weight exp(-9s) leaves exp(s) after removing exp(-R).
    x,w=leggauss(48)
    delays=(1+x)/2
    actual=[]
    free=[]
    for s in delays:
        actual.append(event(s,expm((-1j*B-S/2)*s)@psi))
        free.append(event(s,expm(-1j*B*s)@psi))
        check(abs(actual[-1]-exp(-9*s)*(1/d+(1-1/d)*np.cos(omega*s)**2))<2e-12)
        check(abs(free[-1]-1.)<2e-12)
    def integral(k,z):
        if k==1:
            return np.expm1(z)/z
        return 2*(np.expm1(z)-z)/z**2
    for k in (1,2):
        mass=(w/2)*R**k*(1-delays)**(k-1)*np.exp(-R*(1-delays))/factorial(k-1)
        pmf=exp(-R)*R**k/factorial(k)
        truncated=1-exp(-R)*sum(R**n/factorial(n) for n in range(k))
        limit=truncated-pmf
        exact=pmf*((1+1/d)*integral(k,1)+(1-1/d)*integral(k,1+2j*omega).real)/2
        check(abs(mass@actual-exact)<2e-12)
        check(abs(mass@free-truncated)<2e-12)
        gap=truncated-exact
        check(gap-limit>7e-5)
        print(f"{k:d}    {exact:.8f}   {truncated:.8f}     {gap:.8f}     {limit:.8f}   {gap-limit:.8f}")
    print("All comparisons passed. Synthetic examples only.")


if __name__=="__main__":
    instrument()
    counterexample()
    clock_violation()
