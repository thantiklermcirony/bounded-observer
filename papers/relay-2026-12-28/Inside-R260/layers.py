"""Price of radial layers. Units of area/4 divided by pi."""
from support import propagate,close,invert
from math import sqrt,atanh
from random import Random
def kappa(L,M):
    return 2/(1+sqrt(1+(L/(2*M))**2))
def exact(N,B,q,M):
    # Constant proper density q/2 starting at the inner minimal sphere.
    # With u=1-q, r=2M cosh^2 x and a=sqrt(u)tanh x.
    L=2*N*B
    f=invert(sqrt(1-q)*L/(2*M))
    dr=2*M*f*f/(1-f*f)
    gain=q*dr/2
    analytic=4*gain*(2*M+gain)
    predicted=2*N*N*q*B*B*(1-q)
    assert analytic+1e-11>=kappa(L,M)*predicted
    return analytic,analytic/predicted,kappa(L,M)

def step_stack(N,B,q,M,k):
    # Replace each smooth layer by k equal proper mass sheets at right endpoints.
    r,a=2*M,0.
    tally=0.
    U=0.
    moment=0.
    m=q*B/k
    for j in range(N*k):
        r,a=propagate(r,a,1.,2*B/k)
        h=B*(2*j+2)/k
        c=a-m/r
        assert c>0
        delta=m*(a+c)/2
        inc=4*delta*(2*(M+tally)+delta)
        assert inc>=2*kappa(2*N*B,M)*m*(h-2*U-m)-1e-10
        tally+=delta
        a=c
        U+=m
        moment+=h*m
    close(moment-U*U,N*N*q*B*B*(1-q)+N*q*B*B/k)
    return 4*tally*(2*M+tally)
def main():
    print("Constant proper density. B=2, N=4, q=0.75.")
    print("M, exact gain/pi, ratio to asymptotic, proved lower ratio")
    for M in [4,16,64,256,1024,4096]:
        result=exact(4,2.,.75,M)
        print("%5d  %.9f  %.9f  %.9f"%((M,)+result))
    E=exact(4,2.,.75,16.)[0]
    err=[]
    r,a=propagate(32.,0.,1.,2.)
    assert r*a<1.5
    print('Rejected midpoint discretization. First pre-shell r*a %.7f < sheet mass 1.5.'%(r*a))
    for k in [1,4,16,64,256,1024]:
        y=step_stack(4,2.,.75,16.,k)
        err.append(abs(y-E))
        print("sheets per layer %2d  gain/pi %.9f  absolute error %.3e"%(k,y,err[-1]))
    assert err[-1]<0.03 and all(b<a for a,b in zip(err,err[1:]))
    rng=Random(260)
    for _ in range(140):
        N=rng.randrange(1,15)
        B=rng.uniform(1,3)
        q=rng.uniform(.1,.88)
        M=rng.uniform(2,100)
        exact(N,B,q,M)
        step_stack(N,B,q,M,rng.randrange(1,7))
    print("140 additional parameter sets, continuum and discrete bounds passed.")
    for j in (1,2,4,6,8):
        q=1.-10.**(-j)
        y=exact(4,2.,q,16.)
        print("1-q=1e-%d  exact gain/pi %.10f"%(j,y[0]))
if __name__=='__main__':main()
