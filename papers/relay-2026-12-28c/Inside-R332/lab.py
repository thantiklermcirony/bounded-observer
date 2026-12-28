"""A finite observer at a single vertex, with an optional binary challenge."""
from math import comb, fsum, log, sqrt
from web import np, grid, webs, stiffness, incidence
from packing import angles

def graph(bit):
    p,t = grid(3)
    P,D = webs(p,t)
    u = np.zeros(len(p))
    u[0] = bit*np.log(2)
    K,c,_ = angles(t,u,P)
    B,A = incidence(P).toarray(), incidence(D).toarray()
    Q = np.column_stack((np.sqrt(c[:,None])*B, np.sqrt(2/c[:,None])*A))
    H = np.block([[np.zeros((27,27)),Q.T],[Q,np.zeros((27,27))]])
    G,_,L,_ = stiffness(P,c)
    assert np.max(abs((Q.T@Q)[:9,9:]))<1e-14
    return H,L.toarray(),np.linalg.det(G)


def survival(bit,times):
    H,L,d = graph(bit)
    w,v = np.linalg.eigh(H)
    amp = (v[0]**2)@np.exp(-1j*w[:,None]*times)
    l,r = np.linalg.eigh(L)
    assert np.max(abs(amp-(r[0]**2)@np.cos(np.sqrt(l.clip(0))[:,None]*times)))<1e-11
    return abs(amp)**2


def passive(x,h,T):
    if (x,h)==(1,0):
        return 0,1
    if x==0 and h==T:
        return 1,0
    if x==0 and h>0:
        return 0,h+1
    return x,h


def active(x,h,T):
    return h>>(T-1), (h*2+x)%(2**T)


def trials(T,tick):
    # A uniform binary choice at each step or an averaged Pauli change on a diagonal state.
    states = {(0,0):1.}
    es = []
    for _ in range(T):
        new = {}
        for (x,h),p in states.items():
            for flip in (0,1):
                pair = tick(x^flip,h,T)
                new[pair] = new.get(pair,0)+p/2
        states = new
        es.append(sum(v for (x,h),v in states.items() if x))
    return es


def tail(n,p,k):
    return fsum(comb(n,j)*p**j*(1-p)**(n-j) for j in range(k,n+1))


def lab():
    T = 24
    times = np.arange(3001)/100.
    r0,r1 = [survival(i,times) for i in (0,1)]
    j = np.argmax(r0-r1)
    a,b = r0[j],r1[j]
    assert j==1358 and a>.94 and b<.001
    print('dimension',len(graph(0)[0]),'time selected on grid %.2f'%times[j])
    print('probability of returning at equilibrium %.10f or with the defect %.10f'%(a,b))
    for h in range(1,11):
        assert max(trials(h,active))==0.
        assert trials(h,passive)==[.5*(1-2.**(-i)) for i in range(h)]
        for x in (0,1):
            for f in (passive,active):
                v,m = x,0
                for i in range(h):
                    v,m = f(v,m,h)
                    assert v==0
    assert len({passive(x,m,T) for x in range(2) for m in range(T+1)})==2*(T+1)
    e = sum(trials(T,passive))/T
    print('minimal passive room challenged for 24 steps, mean defect %.9f, return %.9f'%(e,a+(b-a)*e))
    print('binary shift register challenged for 24 steps, mean defect 0, return %.9f'%a)
    pmax = a-(a-b)*3433/24576
    n = 500
    delta = .01
    k = int(np.floor(n*(pmax+delta+sqrt(log(100)/(2*n)))))+1
    print('12-bit twirled ceiling %.9f, with allowance %.9f, reject at %d of %d'%(pmax,pmax+delta,k,n))
    print('binomial tail at upper null %.7g, at lower alternative %.9f'%(
          tail(n,pmax+delta,k),tail(n,a-delta,k)))
    assert tail(n,pmax+delta,k)<.01 and tail(n,a-delta,k)>.99
    # Small coherent measurement with a mark controlled only by center occupation.
    states = []
    for i in (0,1):
        H = graph(i)[0]
        w,v = np.linalg.eigh(H)
        vec = v@(v[0]*np.exp(-1j*times[j]*w))
        marked = np.zeros((2,len(vec)),dtype=complex)
        marked[1,0],marked[0,1:]=vec[0],vec[1:]
        assert abs(np.linalg.norm(marked)-1)<1e-12
        states.append(marked)
    joined = np.stack(states)/sqrt(2)
    assert abs(np.linalg.norm(joined[:,1])**2-(a+b)/2)<1e-12
    print('center-controlled mark checked on both cases and a coherent equal input.')


if __name__=='__main__':
    lab()
