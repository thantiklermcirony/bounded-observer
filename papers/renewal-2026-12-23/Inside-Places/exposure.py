"""Exact finite schedules approaching the exposure-constrained time infimum."""
from optimal import *
from math import asin

def integral(p,e):
    if p<=e/2:
        return asin(sqrt(p/e))
    if p<=1-e/2:
        return pi/4+(p-e/2)/e
    return pi/2+(1-e)/e-asin(sqrt((1-p)/e))

def plan(target,e,N):
    yield e,0.,asin(sqrt(min(target/e,.5)))
    length=min(1-e/2,target)-e/2
    if length>1e-14:
        angle=.5*asin(2*length/N/e)
        for j in range(N):
            yield e/2,e/2,angle
    if target>1-e/2:
        yield e/2,e/2,pi/4-asin(sqrt((1-target)/e))

def simulate(n,e,N):
    M=1<<n
    goal=1-1/M
    # Columns encode labels. Active physical states are supported on the 2(M-1) words.
    S=np.array([[(-1.)**(h+(k&w).bit_count()) for k in range(M)]
                for w in range(1,M) for h in range(2)])
    signs=np.array([[char(k,w) for k in range(M)] for w in range(M)])
    v=np.ones((len(S),1))/np.sqrt(len(S))
    f=S*v
    # Inactive branch is the copied clock with M private orthogonal memory levels.
    b=.6
    omega=np.sqrt((1+b*signs[:,M-1])/M)
    chi=signs[:,M-1]
    mem=signs/np.sqrt(M-1)
    mem[0,:]=0
    base=np.zeros((M,1));base[0]=1
    eye=np.eye(M)
    G=np.ones((M,M))
    p=T=0.
    for x,y,t in plan(goal,e,N):
        assert x+y<=e+1e-12 and x<=1-p+1e-12 and y<=p+1e-12
        # The same isometry works for all labels iff their Gram matrices coincide.
        active=sqrt(x)*v+1j*sqrt(y)*f
        saved=sqrt(max(0,1-p-x))*base+1j*sqrt(max(0,p-y))*mem
        passive=np.kron(omega[:,None],saved)
        before=np.vstack([active,passive])
        assert norm(G-before.conj().T@before)<1e-10
        assert np.max(abs(np.sum(abs(active)**2,axis=0)-e))<1e-10
        after=np.vstack([active*np.exp(1j*t*S),passive*np.repeat(np.exp(1j*t*chi),M)[:,None]])
        G=after.conj().T@after
        p+= (sqrt(y)*cos(t)+sqrt(x)*sin(t))**2-y
        assert norm(G-((1-p)+p*(eye*M-1)/(M-1)))<1e-10
        T+=t
    assert abs(p-goal)<1e-10 and norm(G-eye)<1e-9
    assert T>=integral(goal,e)-1e-10
    return T/atanh(b)
if __name__=='__main__':
    print('b=.6. Perfect final discrimination at every finite schedule.')
    print('n   cap    infimum      32 slices    128 slices   512 slices')
    for n in (2,3,4):
        for e in (1.,.75,.5,.25,.1):
            times=[simulate(n,e,N) for N in (32,128,512)]
            low=integral(1-2.**(-n),e)/atanh(.6)
            assert times[0]>=times[1]-1e-10 and times[1]>=times[2]-1e-10
            print('%d   %.2f   %10.6f  %10.6f    %10.6f   %10.6f'%(n,e,low,*times))
    print('All 45 schedules passed initial Gram, input weight, propagation and final orthogonality tests.')
