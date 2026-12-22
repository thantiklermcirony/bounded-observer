"""Enclose finite ring roots and the independent transfer bound. No external downloads."""
import numpy as np
from scipy.special import loggamma
from flint import arb, acb, ctx
if not __debug__:raise RuntimeError("Run with assertions")
ctx.prec=104
pi=arb.pi()
b=pi.sinh()
def bare(x):
    z=1j*x/(2*np.pi)
    return 4*(loggamma(1+z)-loggamma(.5+z)).imag
def phase(x,mode):
    if mode=="reference":return bare(x)
    if mode=="modified":return bare(x)+8*np.arctan(np.sinh(x)/np.sinh(np.pi))
    return bare(x)+float(mode)*np.sinh(x)
def approximate(N,L,mode):
    # Damped Newton on half of the reflection-symmetric system.
    from scipy.special import digamma
    j=np.arange(N//2)+.5
    x=np.arcsinh(2*np.pi*j/L)
    def fun(y):
        s=np.r_[-y[::-1],y]
        diff=y[:,None]-s[None,:]
        return L*np.sinh(y)+phase(diff,mode).sum(axis=1)-2*np.pi*j,diff
    for _ in range(36):
        val,diff=fun(x)
        if np.max(abs(val))<1e-11:break
        z=1j*diff/(2*np.pi)
        f=2/np.pi*(digamma(1+z)-digamma(.5+z)).real
        if mode=="modified":
            g=np.sinh(np.pi)
            f+=8*g*np.cosh(diff)/(np.sinh(diff)**2+g**2)
        elif mode!="reference":
            f+=float(mode)*np.cosh(diff)
        A=np.diag(L*np.cosh(x)+f.sum(axis=1))-f[:,N//2:]+f[:,:N//2][:,::-1]
        step=np.linalg.solve(A,val)
        for i in range(20):
            y=x-step*(.5**i)
            if np.max(abs(fun(y)[0]))<np.max(abs(val)):
                x=y
                break
        else:raise ArithmeticError('Approximate solve failed')
    assert np.max(abs(fun(x)[0]))<1.e-8
    return np.r_[-x[::-1],x]
def rigorous_phase(x,mode):
    z=acb(0,x/(2*pi))
    p=4*((1+z).lgamma()-(arb(1)/2+z).lgamma()).imag
    if mode=="modified":p+=8*(x.sinh()/b).atan()
    elif mode!="reference":p+=arb(mode)*x.sinh()
    return p
def energy(N,L,mode):
    assert N%2==0
    guess=approximate(N,float(L.mid()),mode)
    pos=[arb(format(float(t),'.16f')) for t in guess[N//2:]]
    x=[-t for t in reversed(pos)]+pos
    assert all(a<c for a,c in zip(x,x[1:]))
    # By oddness the other half has opposite residuals.
    y=[L*t.sinh()-pi*(2*i+1-N) for i,t in enumerate(x)]
    for i in range(N):
        for j in range(i):
            if i+j<N-1:continue
            p=rigorous_phase(x[i]-x[j],mode)
            y[i]+=p
            y[j]-=p
            if i+j!=N-1:
                y[N-j-1]+=p
                y[N-i-1]-=p
    delta=max(float(abs(e).upper()) for e in y)
    assert delta<1e-9 and all(abs(e)<L*arb('1e-10') for e in y),(mode,N,delta)
    avg=sum((t+arb(0,'1e-10')).cosh() for t in x)/N
    return avg
def lattice(N,M,F,xi):
    z=arb(N)/(F*M)
    return xi*(z.asinh()-z/((1+z*z).sqrt()+1))
def show(x):
    # Output centres with an explicit guard on rounding and enclosure.
    a=format(float(x.mid()),'.7f')
    assert abs(x-arb(a))<arb("0.00000006")
    return a
def main():
    M=377
    F=arb('2.60')
    xi=arb('47.07')
    L=arb(M)/xi
    print("M=377 F=2.60 xi=47.07, E/(Q m). Enclosures within 0.00000006 of printed centres.")
    print("Q Qxi/M   lattice_floor   reference   modified   floor_minus_modified")
    for N in [*range(2,65,2),80,96,112,128]:
        floor=lattice(N,M,F,xi)
        ref=energy(N,L,"reference")
        alt=energy(N,L,"modified")
        assert ref>floor
        assert (floor<alt if N<60 else floor>alt)
        print(N,*(show(e) for e in (N/L,floor,ref,alt,floor-alt)))
    # Monotonicity for fixed labels and a fixed circumference in lattice sites.
    print("Sensitivity, Q=128")
    low,hi=arb('46.83'),arb('47.31')
    for s in (low,hi):
        print(*(show(e) for e in (s,lattice(128,M,F,s),energy(128,arb(M)/s,"modified"))))
    assert lattice(128,M,F,low)>arb("3.05")
    assert energy(128,arb(M)/hi,"modified")<arb("1.45")
    # Control: a much weaker purely elastic phase can remain undetectable.
    for t in ("reference","0.000001"):
        print("tiny change",t,show(energy(32,L,t)))
    print("pure added phase, energy at Q=128")
    for z in ("0.05369","0.05370"):
        avg=energy(128,L,z)
        print(z,show(avg))
        if z=="0.05369":assert avg>lattice(128,M,F,xi)
        else:assert avg<lattice(128,M,F,xi)
    print("All interval checks passed.")
if __name__=="__main__":main()
