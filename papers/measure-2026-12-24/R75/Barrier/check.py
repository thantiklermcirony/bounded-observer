"""Independent metric constraints, finite spectral envelopes and orientation controls."""
from math import comb
from flint import arb as A,ctx
import numpy as np
ctx.prec=192
one = A(1)

def bound(m):
    sq = [j*(2*m-j) for j in range(2*m+1)]
    w = [A(s).sqrt()/m for s in sq]
    cost,miss = {},[]
    for j in range(1,2*m):
        group = [k for k in range(1,2*m) if (j-k)%64==0]
        L = sum(w[k] for k in group)
        choices = []
        for side in (-1,1):
            p = j+side
            if sq[p]==0 or any(k!=j and sq[k+side]==sq[p] for k in group):
                continue
            a = w[p]
            reject = [A(0),-a]
            for k in group:
                if k!=j:
                    reject.extend([w[k+side],-w[k+side]])
            bandwidth = A.pi()*L*sum(one/(a-b)**2 for b in reject).sqrt()
            choices.append(4*(one+bandwidth)**2)
        if choices:
            # Any admissible direction proves a bound. Floats only choose which one.
            cost[j] = min(choices,key=float)
        else:
            miss.append(j)
    assert set(miss).issubset({1,2*m-1})
    power = one
    if miss:
        power = 1-2*one/m
        cost.pop(1,None)
        cost.pop(2*m-1,None)
    c = sum(cost.values())
    assert c>0
    return (power/c).sqrt(),miss

def spectral():
    b = {}
    exceptions = []
    for m in range(18,97):
        x,missing = bound(m)
        b[m] = x
        if missing:exceptions.append(m)
    for m in (18,32,48,64,96):
        print('m=%d. Independent commuting metric residual floor'%m,b[m].str(10))
    low = min(b,key=lambda k:float(b[k]))
    print('Weakest computed floor at m=%d'%low,b[low].str(10))
    print('Endpoint-resonant m:',exceptions)
    assert exceptions==[34,66]
    assert all(x>A('.000243') for x in b.values())
    assert all(b[96]<b[m] for m in range(18,96))
    assert b[18]>A('.01959') and b[96]>A('.000243')
    assert b[18]/36>A('.00054')

def small(m):
    # Full balanced sector. Even m gives the parity convention of the m=18 ledger.
    n = 2*m
    words = [x for x in range(2**n) if x.bit_count()==m]
    D = len(words)
    assert D==comb(n,m)
    bits = np.array([[(x>>i)&1 for i in range(n)] for x in words])
    h = np.column_stack([np.zeros(D,dtype=int),np.cumsum(2*bits-1,axis=1)])
    base = np.arange(n+1)%2
    cut = np.maximum(h,base)
    phase = np.ones(D,dtype=complex)
    for j in range(1,n):
        for lo in range(-min(j,n-j),min(j,n-j),2):
            r = -1j if lo>=base[j] else 2*base[j]-1
            phase[h[:,j]>lo] *= r
    norm = lambda A: np.max(abs(A))
    Y = []
    P = []
    scale = []
    for j in range(1,n):
        X = np.zeros((D,D))
        for k,x in enumerate(words):
            if bits[k,j-1]!=bits[k,j]:
                X[words.index(x^(3<<(j-1))),k] = 1
        w = np.sqrt(j*(n-j))/m
        scale.append(w)
        src = w*X
        Y.append(src)
        def orient(z):
            left,right = z[:,None],z[None,:]
            return ((left+right)-1j*(left-right))*src/4
        zL,zR = cut[:,j]-cut[:,j-1],cut[:,j+1]-cut[:,j]
        Qj = orient(zL)
        P.append(Qj)
        assert norm(Qj+orient(zR))<1e-14
        assert norm(Qj-Qj.conj().T)<1e-14
        assert norm(Qj-phase[:,None]*src*phase.conj()[None,:]/2)<1e-14
        # On active hops, i[H,clamped height]/4 is the signed potential.
        active = cut[:,j,None]!=cut[:,j][None,:]
        comm = 1j*src*(cut[:,j][None,:]-cut[:,j,None])/4
        assert norm(Qj*active-comm)<1e-14
    Y = np.array(Y)
    H = sum(Y)
    price = np.array(P)
    edge = np.diff(np.concatenate([np.zeros_like(price[:1]),price,np.zeros_like(price[:1])]),axis=0)
    assert norm(sum(edge))<1e-14
    A,B = P[m-1],P[m]
    scale2 = scale[m-1]*scale[m]
    assert abs(np.linalg.norm(A@B-B@A,2)-scale2/4)<1e-13
    # Two words 001,100 at the central triple with identical external signs.
    p = next(z for z in words if ((z>>(m-1))&7)==4)
    v = np.zeros(D,dtype=complex)
    v[words.index(p)] = 1/np.sqrt(2)
    v[words.index(p^(5<<(m-1)))] = 1j/np.sqrt(2)
    v *= phase
    def sd(T):
        u = T@v
        return np.linalg.norm(u-np.vdot(v,u)*v)
    assert abs(sd(A)*sd(B)-scale2/8)<1e-13
    C,D0 = A+np.diag(h[:,m])/7,B+np.diag(h[:,m+1])/5
    assert abs(abs(np.vdot(v,(C@D0-D0@C)@v))-scale2/4)<1e-13
    # The weighted boundary energy of every balanced string is at least one.
    assert abs(np.min(np.sum(Y**2,axis=(0,1)))-1)<1e-14
    # Diagonal, cut-dependent exits cancel the uniform state's source.
    u = np.ones(D)/np.sqrt(D)
    for y in Y:
        assert norm(y@u-np.sum(y,axis=1)*u)<1e-14
    # A simultaneous quantum reference matches the source without commutativity.
    eye = np.eye(D)/np.sqrt(D)
    for y in Y:assert norm(y@eye-eye@y)<1e-14
    # Trace-dependent speed cost along the moving state.
    eig,U = np.linalg.eigh(H)
    start = words.index((2**m-1)<<m)
    rank = np.sum(h-h[start],axis=1)//2
    depart = (h[:,m]>-m).astype(int)
    assert np.count_nonzero(1-depart)==1
    mask = depart[None,:]-depart[:,None]
    assert norm(mask*(edge[m-1]+H/2))<1e-14
    assert norm(mask*(edge[m]-H/2))<1e-14
    for theta in (.1,.3,.6,.8,1.):
        state = (U*np.exp(-1j*theta*m*eig))@U[start,:]
        p = abs(state)**2
        mean = p@rank
        sd = np.sqrt(p@(rank-mean)**2)
        slope = 2*np.real(np.vdot(state*rank,-1j*H@state))
        assert abs(slope/(2*sd)-1)<2e-12
        assert abs(mean-m*m*np.sin(theta)**2)<2e-12
        assert abs(p[start]-np.cos(theta)**(2*m*m))<2e-12
        for y in Y:
            assert norm(np.real(np.conj(state)*(y@state)))<1e-13
    print('m=%d, %d strings: sign gauge, price differences, idle terms, saturated uncertainty, rank speed passed.'%(m,D))

def local_sign():
    active = np.array([[0,1j],[-1j,0]])/2
    X = np.array([[0,1],[1,0]])
    Z = np.diag([-1,1])
    assert np.max(abs(Z@X+X@Z))==0
    for t in (.1,.55,np.pi/4,1.3):
        psi = np.array([np.cos(t),-1j*np.sin(t)])
        value = np.diag([np.tan(t),1/np.tan(t)])/2
        assert np.max(abs((active-value)@psi))<1e-14
        assert abs(2*np.real(np.conj(psi[1])*(-1j*X@psi)[1])-np.sin(2*t))<1e-14
    print('Signed two-state motion: a time-dependent diagonal fallback matches four interior times.')

def filter_test():
    # One-particle block containing three disjoint triples. Target and
    # rejection frequencies come directly from the m=96 chain weights.
    m = 96
    jobs = (32,96,160)
    w = lambda j: np.sqrt(j*(2*m-j))/m
    A,B = np.zeros((9,9)),np.zeros((9,9))
    blocks = []
    for i,j in enumerate(jobs):
        x = 3*i
        A[x,x+1] = A[x+1,x] = w(j-1)
        T = np.zeros_like(A)
        T[x+1,x+2] = T[x+2,x+1] = w(j)
        B += T
        blocks.append(T)
    eigen,U = np.linalg.eigh(A)
    def evolve(M,t):
        V = (U*np.exp(1j*t*eigen))@U.T
        return V@M@V.conj().T
    freq = [0]+[s*w(k-1) for k in jobs for s in (-1,1)]
    for i,j in enumerate(jobs):
        got = np.zeros_like(A,dtype=complex)
        for sign in (-1,1):
            target = sign*w(j-1)
            op = B.copy()
            for nu in freq:
                if nu==target:continue
                a = np.pi/(2*(target-nu))
                op = (np.exp(-1j*a*nu)*evolve(op,a)-np.exp(1j*a*nu)*evolve(op,-a))/(2j)
            got+=op
        assert np.max(abs(got-blocks[i]))<1e-12
    print('Three folded terms in slot 32 recovered by sine filters (<1e-12).')

def tangent_witness():
    # Endpoints m-18. Every central valley here is already at the cap.
    for m in range(19,97):
        slopes = [-1]*(m-18)+[1]*18+[-1,1]+[1]*(m-19)+[-1]*17
        assert len(slopes)==2*m and sum(slopes)==0
        for t in (0,1):
            h = [m-18+sum(slopes[:m+x]) for x in (0,1,2)]
            assert h==[18,17+2*t,18]
            clipped = [min(18-x,max(x%2,y)) for x,y in enumerate(h)]
            assert clipped==[18,17,16]
            assert clipped[1]-clipped[0]==clipped[2]-clipped[1]==-1
            slopes[m],slopes[m+1] = slopes[m+1],slopes[m]
    print('Every m=19..96 admits a capped idle rise with equal signs on the two physical edges.')

if __name__=='__main__':
    spectral()
    filter_test()
    tangent_witness()
    for m in (2,4):
        small(m)
    local_sign()
