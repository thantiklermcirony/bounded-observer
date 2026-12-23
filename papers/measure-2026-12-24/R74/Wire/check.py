"""Private directed edges. Exact rational ring and finite quantum controls."""
from collections import Counter
from fractions import Fraction as Q
from math import prod
from random import Random
import numpy as np

# Coordinates are (x,y,T,F), with the q=0 target in Cartesian coordinates.
# One packet is (lower endpoint, upper endpoint, f, marker).
J = 65536
B = Q(1, 64*16)
R2 = Q(1, 4096**2)

def d(n):
    return Q(2,127+2*n)

def E(f):
    return d(10)*(f-f*f/2)

def price(X,Y,n,f):
    chord = (Y[0]-X[0])**2+(Y[1]-X[1])**2
    return ((Y[2]-X[2])**2+R2*chord)/(2*d(n))+B+E(f)

def invariants(plus,minus,n):
    (x,y,u,_),(z,w,v,_) = plus,minus
    for A,C,f,_ in (plus,minus):
        assert C[3]-A[3]==price(A,C,n,f)
        assert C[2]>A[2]
    def wedge(A,C):
        return A[0]*C[1]-A[1]*C[0], A[0]-C[0], A[1]-C[1]
    currents = tuple((l+r)/(2*d(n)) for l,r in zip(wedge(x,y),wedge(z,w)))
    return ((y[2]-x[2]+w[2]-z[2])/d(n)+u+v,
            (y[3]-x[3])-(w[3]-z[3]), currents)

def launch():
    a = Q(1,128)
    u = Q(3,20)
    v = u+6*d(1)
    X = (u,Q(0),Q(0),Q(0))
    wires = {}
    for i in range(1,64,2):
        x,y = (v*(1-a*a)/(1+a*a),v*2*a/(1+a*a)) if i==15 else (v,Q(0))
        Y = (x,y,d(1))
        Y += (price(X,Y,1,Q(0)),)
        for sign in (1,-1):
            cell = (i+sign)%64
            marker = {(0,1):'write',(48,1):'read',(16,-1):'transport'}.get((cell,sign),'')
            wires[(1,cell,sign)] = (X,Y,Q(0),marker)
    return wires

def cut(wires):
    # Each logical vertex has exactly two endpoint copies, including on ragged cuts.
    counts, labels = Counter(), {}
    assert len(wires)==64
    for (n,i,s),(X,Y,_,_) in wires.items():
        for key,data in (((n-1,i),X),((n,(i-s)%64),Y)):
            counts[key] += 1
            assert labels.setdefault(key,data)==data
    assert len(counts)==64 and set(counts.values())=={2}

def run(j,seed=None):
    rnd = Random(seed)
    wires = launch()
    cut(wires)
    write = read = None
    events = set()
    history = []
    for _ in range(32*17):
        choices = sorted((n,i) for n,i,s in wires if n<=17 and s==1 and (n,i,-1) in wires)
        n,i = choices[0] if seed is None else rnd.choice(choices)
        assert (n,i) not in events
        events.add((n,i))
        history.append(n)
        plus = wires.pop((n,i,1))
        minus = wires.pop((n,i,-1))
        charge,period,currents = invariants(plus,minus,n)
        (S,L,f,tag),(S2,R,g,other) = plus,minus
        assert S==S2
        rho = d(n+1)/d(n)
        N = tuple((1+rho)*(L[p]+R[p])/2-rho*S[p] for p in range(3))
        if (tag,other)==('write','transport'):
            assert (n,i)==(9,8) and f==g==0 and L[2]==R[2]
            write = (S,L,R)
            f = g = Q(j,4*J)
            N = N[:2]+(N[2]-d(n+1)*f,)
            assert price(L,N,n+1,g)==price(L,N[:2]+(L[2]+d(n+1),),n+1,Q(0))
        else:
            assert all(((1+rho)*(L[p]+R[p])/2-N[p])/rho==S[p] for p in range(3))
        if (tag,other)==('read','transport'):
            assert (n,i)==(17,0)
            # No pointer query. The turn is retained here by its tangent.
            read = (R[3]-L[3],S[1]/S[0])
        N += (L[3]+price(L,N,n+1,g),)
        outp = (R,N,f,tag)
        outm = (L,N,g,other)
        assert invariants(outp,outm,n+1)==(charge,period,currents)
        wires[(n+1,(i+1)%64,1)] = outp
        wires[(n+1,(i-1)%64,-1)] = outm
        cut(wires)
    assert write is not None and read is not None
    assert (seed is None)==(history==sorted(history))
    return wires,write,read

def rings():
    c = prod(Q(128+2*n,129+2*n) for n in range(10,17))
    d0,e = d(10),d(17)
    base = run(0)
    for j in (0,J//2,J-1):
        v = run(j) if j else base
        assert run(j,74)==v
        assert v[1]==base[1] and v[2][1]==base[2][1]
        f = Q(j,4*J)
        delta = v[2][0]-base[2][0]
        assert delta==d0*(1-c)*f+d0*(d0*c*c/e-1)*f*f/2
        if j==J//2:
            middle = delta
    print('Exact flat ring. Three words, two orders, 544 collisions per run, matching complete final cuts.')
    print('Clock charge, signed scale, three currents, both edge prices and all duplicate endpoints agree after every collision.')
    return base[1],middle

def gate(field):
    S,L,R = field
    J0 = 16
    rho = d(10)/d(9)
    distinct, old_scale, new_scale = set(),set(),set()
    for j in range(J0):
        f = Q(j,4*J0)
        s = S[:2]+(L[2]-d(9)*(1-f),)
        s += (L[3]-price(s,L,9,f),)
        n = tuple((1+rho)*(L[p]+R[p])/2-rho*s[p] for p in range(3))
        n += (L[3]+price(L,n,10,f),)
        vals = invariants((s,L,f,''),(s,R,f,''),9)
        assert vals==invariants((R,n,f,''),(L,n,f,''),10)
        distinct.add(vals)
        old_scale.add(s[3])
        new_scale.add(n[3])
    assert len(distinct)==len(new_scale)==1 and len(old_scale)==J0
    a = np.ones(J0//8)
    for _ in range(7):
        a = np.convolve(a,np.ones(J0//8))
    a = np.pad(a,(0,J0-len(a)))
    a /= np.linalg.norm(a)
    v = a-np.eye(J0)[0]
    A = np.eye(J0)-2*np.outer(v,v)/(v@v)
    x = np.arctan(float(S[1]/S[0]))
    t = np.arange(J0)
    Qfft = np.exp(2j*np.pi*np.outer(t,t)/J0)/np.sqrt(J0)
    def meter(value,period):
        return (Qfft*np.exp(-2j*np.pi*t*value/period))@A
    V = meter(x,.008)
    Z = np.zeros_like(V)
    W = np.block([[Z,V.conj().T],[V,Z]])
    assert np.max(abs(W@W-np.eye(2*J0)))<5e-14
    # Matched edge labels form the diagonal of the two-port amplitude array.
    # The completion is identity on all other labels.
    def apply(state):
        out = state.copy()
        np.fill_diagonal(out,W@np.diag(state))
        return out
    rng = np.random.default_rng(740)
    state = rng.normal(size=W.shape)+1j*rng.normal(size=W.shape)
    state /= np.linalg.norm(state)
    assert np.max(abs(apply(apply(state))-state))<5e-14
    i = np.arange(J0)
    init = np.zeros_like(W)
    init[i,i] = V.conj().T[:,0]
    j = J0
    assert abs(apply(init)[j,j]-1)<5e-14
    # A which-word leak leaves an incoherent mixture of input basis labels.
    lost = sum(abs(V[0,:])**4)
    assert lost<.2
    # Exercise every output branch through the second collision. Its two
    # meters have no input other than the local contrast and late angle.
    branches = []
    for k in range(J0):
        direct = run(k*(J//J0))
        assert run(k*(J//J0),740+k)==direct
        contrast,slope = direct[2]
        scales = meter(float(contrast),.0005)[:,0]
        angles = meter(np.arctan(float(slope)),.008)[:,0]
        branches.append(np.outer(np.kron(scales,angles),V[k,:]))
    joint = np.vstack(branches)
    assert joint.shape==(4096,16)
    assert np.max(abs(joint.conj().T@joint-np.eye(J0)))<2e-13
    print('Coherent 16-word write. One charge sector, 16 old scales, one new scale.')
    print('All 16 outputs propagated in two orders. 4096 by 16 joint map isometric to <2e-13 entrywise.')
    print('Inverse-prepared input gives selected output with probability 1. After a word leak %.6f.'%lost)

def independent_control(delta):
    r = delta*2000  # phase contrast in cycles
    assert Q(3,20)<r<Q(19,125)
    gap = abs(np.sin(3*np.pi*float(r)))
    assert gap>.98
    print('Independent-control stress test. Contrast %.9f cycles. Reverse trace distance %.8f.'%(float(r),gap))

def causal():
    # Four collision centers per layer. Two qubits arrive at each one.
    # Relabel centers so + goes to i+1 and - to i.
    rng = np.random.default_rng(74)
    def layer():
        M = np.eye(1)
        for _ in range(4):
            q,_ = np.linalg.qr(rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)))
            M = np.kron(M,q)
        return M
    def route(M):
        axes = [6,1,0,3,2,5,4,7,8]
        return M.reshape(*([2]*8),256).transpose(axes).reshape(256,256)
    U = route(layer()@route(layer()))
    assert np.max(abs(U.conj().T@U-np.eye(256)))<1e-13
    def residual(T):
        # Pull back all matrix units on pair zero, including 12 off-diagonals.
        # Pair one of the initial row lies outside the two-step past.
        parts = T.reshape(4,64,256)
        worst = 0.
        for a in parts:
            for b in parts:
                op = (a.conj().T@b).reshape([4]*8)
                op = op.transpose(1,0,2,3,5,4,6,7).reshape(4,64,4,64)
                mean = np.trace(op,axis1=0,axis2=2)/4.
                err = op - np.eye(4)[:,None,:,None]*mean[None,:,None,:]
                worst = max(worst,np.max(abs(err)))
        return worst
    assert residual(U)<1e-13
    # A planted extra signal path, swapping the home and outside input pairs.
    bad = U.reshape(256,4,4,4,4).swapaxes(1,2).reshape(256,256)
    assert residual(bad)>.01
    print('Eight qubits. All 16 local matrix units pass the two-step support test (<1e-13).')
    print('A deliberately misrouted outside input fails the same test (>0.01).')

if __name__=='__main__':
    field,delta = rings()
    gate(field)
    independent_control(delta)
    causal()
