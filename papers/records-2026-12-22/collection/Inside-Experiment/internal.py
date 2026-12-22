"""Finite autonomous dust clock. Units hbar=c=1.
The reference output uses NumPy, double precision, and no physical input data.
"""
from math import acos, comb, cos, exp, log, pi, sin, sqrt
import numpy as np


def path(n):
    """Clock Hamiltonian H/(hbar omega), without dressing."""
    j=np.arange(1,n+1,dtype=float)
    off=-.5*np.sqrt(j*(n+1-j))
    return np.diag(off,1)+np.diag(off,-1)+.5*n*np.eye(n+1)


def packet(n,theta):
    """Up to a global phase. A real matrix H gives conjugate opposite packets."""
    p=np.array([sqrt(comb(n,j))*cos(theta/2)**(n-j)*(1j*sin(theta/2))**j
                for j in range(n+1)])
    return p


def spectrum(n):
    e,U=np.linalg.eigh(path(n))
    assert np.max(np.abs(e-np.arange(n+1)))<1.e-10
    return e,U


def travel(e,U,s,theta):
    return U@((U.T@s)*np.exp(-1j*theta*e))


def powder(n):
    return np.array([comb(n,j)*2.**(-n) for j in range(n+1)])


def probability(n,p,j0):
    return sum(comb(n,j)*p**j*(1.-p)**(n-j) for j in range(j0,n+1))


def gate(n,x):
    """Follow the four controlled swaps for x=+1 or -1, blank zero."""
    assert n%8==0 and abs(x)==1
    def swap(source,target):
        return source if target==0 else (0 if target==source else target)
    y=r=d=0
    history=[]
    for j in range(n+1):
        if j==n//8:y=swap(x,y)
        if j==n//4:r=swap(y,r)
        if j==3*n//8:y=swap(x,y)
        if j==n//2:d=swap(r,d)
        history.append((y,r,d))
    assert history[0]==(0,0,0) and history[-1]==(0,x,x)
    return history


def check_run(n):
    e,U=spectrum(n)
    s=packet(n,0.)
    assert np.max(np.abs(abs(U.T@s)**2-powder(n)))<1.e-11
    for x in (+1,-1):
        g=gate(n,x)
        for t in (0.,.125,.5,.75,1.,1.5):
            theta=4*pi*t/3
            p=abs(travel(e,U,s,theta))**2
            assert np.max(abs(p-abs(packet(n,theta))**2))<1.e-11
            ok=sum(z for j,z in enumerate(p) if g[j]==(0,x,x))
            assert abs(ok-probability(n,sin(theta/2)**2,n//2))<1.e-11
            if t==.75:assert abs(1-ok)<1.e-11
            if t==1.5:assert p[0]>1-1.e-11


def dimension_error(n):
    """Absolute dynamics in an initially contracting flat torus. D_flat=1, m0=1."""
    floor=.5
    invtime=1.
    m0=1.
    gnu=invtime**2*(1.-floor**1.5)**2/(6*pi)
    Dmax=(acos(sqrt(floor))+sqrt(floor*(1-floor)))*sqrt(3/(8*pi*gnu))
    c=2*pi*n/3*invtime
    E=.5*(c*c+c*sqrt(c*c+4*m0))
    b=1./(invtime*sqrt(m0+E))
    assert abs(E*b/(2*pi*n/3)-1.)<1.e-12
    assert b<=Dmax/sqrt(m0+E)
    omega=2*E/n
    tc=1/sqrt(6*pi*gnu*(m0+E))
    for t in (0.,.125*b,.5*b,.75*b,b):
        y=(1-t/tc)**(2/3)
        rate=-2/(3*(tc-t))
        assert abs(rate**2*y**3/(8*pi*gnu*(m0+E)/3)-1)<1.e-12
    assert abs(y-floor)<1.e-12 and abs(omega*b-4*pi/3)<1.e-12
    miss=probability(n,.25,n//2+1)
    early=probability(n,sin(pi/12)**2,n//4)
    ceiling=(sqrt(3.)/2)**n
    assert miss<ceiling
    assert log(1./miss)<pi*E*b and log(1./miss)<(n+1)*log(64)
    return b,E,early,miss,ceiling


def detune(n,lam):
    b,E,_,_,_=dimension_error(n)
    S=lam*sqrt((1+E)/(1+lam*E))
    def success(factor):
        return probability(n,sin(2*pi*factor/3)**2,n//2)
    t=1/sqrt(1+lam*E)
    assert abs((2*E/n)*lam*t-4*pi*S/3)<1.e-11
    assert t<b and .75<S<1.125 and lam>1.125
    assert success(S)>.5 and success(lam)<.5
    return S,success(S),success(lam)


def reverse_clock(n):
    e,U=spectrum(n)
    z=packet(n,pi/6)
    lost=np.sum(abs(z[n//8:])**2)
    z[n//8:]=0.
    z/=np.linalg.norm(z)
    assert np.max(abs(abs(U.T@z)**2-abs(U.T@z.conj())**2))<1.e-13
    assert abs(np.vdot(z,path(n)@z).real-n/2)<1.e-9
    good=[]
    for sign,y in [(1,z),(-1,z.conj())]:
        p=abs(travel(e,U,y,pi/2))**2
        q=sum(p[n//2:])
        assert abs(q-probability(n,.5+.25*sign,n//2))<=sqrt(lost)+1.e-11
        good.append(q)
    return lost,good[0],good[1],max(0.,1.-2.*(sqrt(lost)+(sqrt(3.)/2)**n))


def relational(n):
    e,U=spectrum(n)
    v=packet(n,0.)
    H=path(n)
    omega=U*np.conj(U[0,:])[None,:]
    # Column j has reference energy n-j.
    assert np.linalg.norm(H@omega-omega*np.arange(n+1)[None,:])<1.e-10
    for j in (0,n//4,n//2,3*n//4,n):
        theta=2*pi*j/(n+1)
        ref=np.exp(-1j*theta*(n-np.arange(n+1)))/sqrt(n+1)
        cond=omega@ref.conj()
        assert abs(np.linalg.norm(cond)**2-1./(n+1))<1.e-12
        assert abs(abs(np.vdot(cond,travel(e,U,v,theta)))**2*(n+1)-1.)<1.e-10
    assert abs(np.sum(abs(omega[n//2:,:])**2)-
               (.5+.5*(comb(n,n//2)/2.**n)**2))<1.e-10


if __name__=="__main__":
    print("Integrated proper-time Hamiltonian and dust evolution, hbar=D_flat=m0=1")
    print(" N   deadline      excitation    prewrite       max_miss       exp_ceiling")
    for n in (8,16,32,64,128,256):
        check_run(n)
        print("%3d %.8e %.8e %.8e %.8e %.8e"%(n,*dimension_error(n)))
    print("Phase reversal at 3/8 of deadline, same mass law and initial occupation")
    print(" N  discarded   success_forward  success_reverse  guaranteed_difference")
    for n in (16,32,64,128,256):
        print("%3d %.6e %.10f %.10f %.10f"%(n,*reverse_clock(n)))
    print("Detuning 1.2, actual phase ratio and completed-report probabilities")
    print(" N  phase_ratio  coupled_end   frozen_deadline")
    for n in (32,64,128,256):
        print("%3d %.10f %.10f %.10f"%(n,*detune(n,1.2)))
    for n in (8,32,128):
        relational(n)
    print("Three fixed-total-energy history checks and the exact blank recurrence passed.")
