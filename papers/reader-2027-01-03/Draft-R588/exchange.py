"""Occupation-only reconstruction in a fixed hard-core sector.
NumPy only. Ideal observable word coefficients computed by projected derivatives.
"""
from itertools import combinations, permutations
from collections import deque
from math import sqrt, pi
import numpy as np

def edge(x,y):
    return tuple(sorted((x,y)))

def swap(x,s):
    return x^s if (x&s).bit_count()==1 else x

def slots(S):
    return [(x,y) for x,y in combinations(S,2) if (x^y).bit_count()==2]

def sector(n,k):
    return [x for x in range(1<<n) if x.bit_count()==k]

def unit(z):
    return z/abs(z)

def build(S,links,F=False,rng=None):
    H=np.zeros((len(S),len(S)),complex)
    for i,x in enumerate(S):
        if rng is not None:H[i,i]=rng.normal()
        for j,y in enumerate(S[:i]):
            d=x^y
            if d not in links:continue
            # For x>y the particle hopped toward the larger site label.
            lower=d&-d
            between=((d^lower)-1)^(2*lower-1)
            h=links[d]*((-1)**(x&between).bit_count() if F else 1)
            if rng is not None:h*=(.5+rng.random())*np.exp(6j*rng.random())
            H[i,j],H[j,i]=h,h.conjugate()
    return H

def close(a,b):
    assert np.max(np.abs(np.asarray(a)-np.asarray(b)))<2e-8

def basis(i,j,N):
    v=np.zeros((N,N),complex)
    v[i,j]=1
    if i!=j:v[j,i]=1
    return v

def pulse_test(S,H,links,site):
    """Map projected derivative data into slot coordinates using the root pulse.
    The two entries of each complex coordinate are scalar path overlaps.
    No Hamiltonian matrix is passed into reconstruct().
    """
    pairs=slots(S);N=len(S);I={x:i for i,x in enumerate(S)}
    root=next(p for p in pairs if p[0]^p[1] in links and (p[0]^p[1])&(1<<site))
    def derivative(A):
        return -1j*(H@A-A@H)

    def transition(p,s):
        x,y=p
        return edge(swap(x,s),swap(y,s))
    def block(p,s,V):
        x,y=p
        a,b=transition(p,s)
        R=derivative(V)
        if x not in (a,b) and y not in (a,b):
            # All four bits must differ. Only these XOR entries survive.
            mask=(np.bitwise_xor.outer(S,S)==((x^y)|s))
            R=derivative(mask*R)
        return basis(I[a],I[b],N)*R

    def launch(p):
        x,y=map(I.get,p)
        return basis(x,y,N)*derivative(basis(y,y,N))

    def inner(A,B):
        return np.vdot(A,B).real
    def normalized(A):
        return A/sqrt(inner(A,A))

    # A signed phase on one site supplies i times the vertical coordinate
    # after multiplying by its known sign. At most one pulse per scalar.
    root0=normalized(launch(root))
    d=np.array([(-1j if x&(1<<site) else 1) for x in S])
    tag=1 if root[0]&(1<<site) else -1
    root1=-tag*d[:,None]*root0*d.conj()[None,:]
    frames={root:(root0,root1)}
    queue=deque([root])
    while queue:
        p=queue.popleft()
        for s in links:
            q=transition(p,s)
            if q in frames:continue
            sign=1 if swap(p[0],s)<swap(p[1],s) else -1
            frames[q]=(normalized(block(p,s,frames[p][0])),
                       sign*normalized(block(p,s,frames[p][1])))
            queue.append(q)
    assert len(frames)==len(pairs)
    def get(p,V):
        e,f=frames[p]
        return inner(e,V)+1j*inner(f,V)
    h={};gradient={};T={}
    for p in pairs:
        x,y=p
        gradient[p]=-get(p,derivative(frames[p][0])).imag
        if x^y in links:
            h[p]=1j*get(p,launch(p))/sqrt(2)
        for s in links:
            q=transition(p,s)
            if q==p:continue
            R=block(p,s,frames[p][0])
            w=get(q,R)
            if swap(x,s)>swap(y,s):w=w.conjugate()
            T[x,y,s]=w
    return h,gradient,T

def from_unpulsed_gram(S,links,site,observed):
    # Pulse test arrays here are a convenient way of evaluating the same
    # mathematical scalar products in a common plane. Each actual Gram entry
    # has an alternative implementation by reversal of an unpulsed word.
    pairs=slots(S)
    root=next(p for p in pairs if p[0]^p[1] in links and (p[0]^p[1])&(1<<site))
    det={root:1}
    q=deque([root])
    while q:
        x,y=q.popleft()
        for s in links:
            a,b=swap(x,s),swap(y,s)
            p=edge(a,b)
            if p in det:continue
            det[p]=det[x,y]*(1 if a<b else -1)
            q.append(p)
    h,g,T=observed
    # For each event only the real and imaginary coordinates in its root
    # transport matter. The launch vector at root has been normalized to 1.
    z=[1+0j];sign=[1]
    for p,val in h.items():
        z.append(-1j*sqrt(2)*val);sign.append(det[p])
    for p,val in g.items():
        z.append(-1j*val);sign.append(det[p])
    for (x,y,s),val in T.items():
        a,b=swap(x,s),swap(y,s)
        z.append(val);sign.append(det[edge(a,b)]*(1 if a<b else -1))
    sign=np.array(sign)
    U=np.column_stack((np.real(z),np.imag(z)*sign))
    gram=U@U.T
    # Discard both axes, then factor Gram using w and one perpendicular part.
    re=gram[0,:].copy()
    gram-=np.outer(re,re)
    pivot=np.argmax(gram.diagonal())
    im=gram[pivot]/sqrt(gram[pivot,pivot]) if gram[pivot,pivot]>1e-12 else np.zeros_like(re)
    it=iter((re+1j*im*sign)[1:])
    h0={p:1j*next(it)/sqrt(2) for p in h}
    g0={p:-next(it).imag for p in g}
    T0={p:next(it) for p in T}
    return h0,g0,T0

def reconstruct(S,links,observed):
    """Infer one representative modulo diagonal phases and one energy offset."""
    h,gradient,T=observed
    pairs=slots(S)
    def oriented(t,x,y):
        return t[x,y] if x<y else np.conj(t[y,x])
    kappa={}
    for x,y in pairs:
        for s in links:
            a,b=swap(x,s),swap(y,s)
            if edge(a,b)==(x,y):
                w=1
            else:
                z=1
                if a!=x:z*=-1j*oriented(h,a,x)
                if b!=y:z*=1j*np.conj(oriented(h,b,y))
                if a!=x and b!=y:z*=2
                w=z/T[x,y,s]
            kappa[x,y,s]=w
            kappa[y,x,s]=np.conj(w)
    tri={}
    frontier=deque()
    def put(x,y,z,w):
        if (x,y,z) in tri:
            close(tri[x,y,z],w);return
        for i,j,k in [(x,y,z),(y,z,x),(z,x,y)]:
            tri[i,j,k]=w
            tri[i,k,j]=np.conj(w)
        frontier.append((x,y,z))
    count=0
    for x,y,z in combinations(S,3):
        if not all((a^b).bit_count()==2 for a,b in ((x,y),(y,z),(z,x))):continue
        count+=1
        for i,j,k in [(x,y,z),(y,z,x),(z,x,y)]:
            if j^k in links:
                put(i,j,k,np.conj(kappa[i,j,j^k]))
    while frontier:
        x,y,z=frontier.popleft()
        for s in links:
            w=tri[x,y,z]*kappa[x,y,s]*kappa[y,z,s]*kappa[z,x,s]
            put(swap(x,s),swap(y,s),swap(z,s),w)
    assert len(tri)==6*count
    # Choose one unit phase on each rooted tree edge of the Johnson graph.
    b={}
    V={S[0]:0.}
    queue=deque([S[0]])
    while queue:
        x=queue.popleft()
        for y in S:
            if (x^y).bit_count()!=2 or y in V:continue
            b[x,y]=b[y,x]=1
            V[y]=V[x]+(gradient[y,x] if y<x else -gradient[x,y])
            queue.append(y)
    while len(b)<2*len(pairs):
        before=len(b)
        for (x,y,z),w in tri.items():
            if (x,y) in b and (y,z) in b:
                u=w/(b[x,y]*b[y,z])
                if (z,x) in b:close(b[z,x],u)
                b[z,x],b[x,z]=u,np.conj(u)
        assert len(b)>before
    M=np.diag([V[x] for x in S]).astype(complex)
    for i,x in enumerate(S):
        for j,y in enumerate(S[:i]):
            if (x^y) in links:
                z=b[x,y]*oriented(h,x,y)
                M[i,j],M[j,i]=z,np.conj(z)
    return M

def align(A,B):
    # Can B be obtained from A by diagonal rephasing and a scalar?
    N=len(A)
    g=np.zeros(N,complex);g[0]=1
    queue=deque([0])
    while queue:
        j=queue.popleft()
        for i in range(N):
            if g[i]==0 and abs(A[i,j])>1e-9:
                g[i]=g[j]*unit(B[i,j]/A[i,j]);queue.append(i)
    assert min(abs(g))>.99
    return np.allclose(g[:,None]*A*g.conj()[None,:]+(B[0,0]-A[0,0])*np.eye(N),B,rtol=0,atol=1e-8)

def propagate(H,t):
    w,V=np.linalg.eigh(H)
    return (V*np.exp(-1j*w*t))@V.conj().T

def sample(S,H,rng):
    x,y=rng.choice(S,size=2)
    a=np.eye(len(S))[:,S.index(x)]
    for _ in range(3):
        a=propagate(H,rng.uniform(.1,2))@a
        j=1<<rng.integers(max(S).bit_length())
        a=a*((np.array(S)&j)==(y&j))
    return abs(propagate(H,.61)@a)**2

def run():
    rng=np.random.default_rng(588)
    trials=pairs=records=0
    for n in range(2,7):
        for mode in ('path','star','dense'):
            e=[(i-1,i) for i in range(1,n)] if mode=='path' else (
                [(0,i) for i in range(1,n)] if mode=='star' else list(combinations(range(n),2)))
            links={(1<<a)+(1<<b):1 for a,b in e}
            for k in range(1,n):
                S=sector(n,k)
                H=build(S,links,rng=rng)
                for site in {0,n-1}:
                    observed=pulse_test(S,H,links,site)
                    M=reconstruct(S,links,observed)
                    assert align(H,M)
                    F=reconstruct(S,links,from_unpulsed_gram(S,links,site,observed))
                    assert align(H,F) or align(-H.conj(),F)
                    trials+=1
                    pairs+=len(slots(S))
                g=np.exp(3j*rng.normal(size=len(S)))
                H2=-g[:,None]*H.conj()*g.conj()[None,:]+2*np.eye(len(S))
                for _ in range(6):
                    state=rng.bit_generator.state
                    p=sample(S,H,rng)
                    rng.bit_generator.state=state
                    close(p,sample(S,H2,rng));records+=1
    print('Pulsed and Gram inversions each, varying fields and hoppings',trials,'slots',pairs)
    print('Unpulsed reflected histories matched',records)


    # Irregular graph, with all occupation-only plane axes collinear after
    # rephasing. This exercises the rank-one Gram case in every sector.
    L={3:1,5:1,9:1,12:1,24:1}
    for k in range(1,5):
        S=sector(5,k)
        raw=np.triu(build(S,L,rng=rng),1)
        H0=1j*(abs(raw)-abs(raw.T))
        g=np.exp(4j*rng.normal(size=len(S)))
        H=g[:,None]*H0*g.conj()[None,:]
        measured=pulse_test(S,H,L,2)
        check=from_unpulsed_gram(S,L,2,measured)
        assert align(H,reconstruct(S,L,check))
    print('Irregular graph collinear cases passed in all four nontrivial fillings')

def star():
    S=sector(4,2)
    links={3:2,5:sqrt(1.5),9:sqrt(1.5)}
    hb,hf=[build(S,links,v) for v in (False,True)]
    i,j=S.index(3),S.index(12)
    P=lambda H,t:abs(propagate(H,t)[j,i])**2
    close(np.linalg.eigvalsh(hb),[-3,-2,-1,1,2,3])
    close([P(hb,pi/2),P(hf,pi/2)],[1,0])
    close([P(hf,t) for t in np.linspace(0,2*pi,101)],0)
    print('Weighted Y, CA to BD at t=pi/2, probabilities %.9f %.9f'%(P(hb,pi/2),P(hf,pi/2)))
    tested=0
    for p in range(1,32,2):
        for q in range(1,p,2):
            a=p-q;b=sqrt(p*q/2)
            h=build(S,{3:a,5:b,9:b})
            if (p+q)%4==0:
                close(P(h,pi/2),1)
                assert p*p+q*q-p*q>=7
                tested+=1
            else: assert P(h,pi/2)<.999999
    print('Perfect-transfer integer pairs through p=31:',tested)
    pert=0
    rng=np.random.default_rng(42)
    for _ in range(50):
        K=rng.normal(size=(6,6))+1j*rng.normal(size=(6,6))
        K=K+K.conj().T
        K*=.06/np.linalg.norm(K,2)
        assert 1-P(hb+K,pi/2)<.01 and P(hf+K,pi/2)<.01
        pert+=2
    print('Generator perturbations at norm 0.06 passing one-percent bound',pert)
    result=[]
    for sign in [1,-1]:
        H=np.array([[sign,sqrt(2)],[sqrt(2),-sign]])/sqrt(3)
        U=propagate(H,pi/3)
        result.append(abs((U@np.diag([-1j,1])@U)[0,0])**2)
    close(result,[1,0])
    print('Two-site calibrated sign return %.9f %.9f'%tuple(result))

def classes():
    cases=0
    for n in range(2,6):
        # All labelled connected simple graphs up through five vertices.
        edges=[(1<<i)+(1<<j) for i,j in combinations(range(n),2)]
        for mask in range(1<<len(edges)):
            L={d:1 for j,d in enumerate(edges) if mask>>j&1}
            reachable=1
            for _ in range(n):
                for d in L:
                    if reachable&d:reachable|=d
            if reachable+1!=1<<n:continue
            deg=[sum(bool((1<<i)&d) for d in L) for i in range(n)]
            for k in range(1,n):
                S=sector(n,k)
                hb,hf=[build(S,L,v) for v in (False,True)]
                indist=align(hb,hf) or align(-hb.conj(),hf)
                expect=(max(deg)>=3 and 2<=k<=n-2) or (
                    min(deg)==max(deg)==2 and n%2==k%2==0)
                assert indist!=expect
                cases+=1
    print('Classification checks over all connected n=2..5 graphs and occupancies',cases)
    for n in range(3,9):
        L={(1<<j)+(1<<((j+1)%n)):1 for j in range(n)}
        for k in range(1,n):
            S=sector(n,k)
            hb,hf=[build(S,L,v) for v in (False,True)]
            assert align(hb,hf)==(k%2==1)
            assert (align(hb,hf) or align(-hb,hf))==(k%2==1 or n%2==1)
    print('Cycle checks through n=8 passed')

def instrument():
    # Demonstrate one physical spectator transport with time samples.
    # Initial 01, terminal 13. Coherences 01/02 then 31/32.
    # Four-bit XOR dephasing and pair filters expanded directly.
    S=sector(4,2)
    links={3:1,6:1,9:1,12:1}
    H=build(S,links)
    A=basis(S.index(3),S.index(3),len(S))
    B=basis(S.index(10),S.index(10),len(S))
    def filt(x,y):
        v=np.array([q in (x,y) for q in S])
        a=np.array([q==x for q in S])
        b=np.array([q==y for q in S])
        return [(1,np.outer(v,v)),(-1,np.outer(a,a)),(-1,np.outer(b,b))]
    xor=np.bitwise_xor.outer(S,S)
    masks=[((-1)**m.bit_count(),(xor&m)==0) for m in range(16)]
    rates=[]
    for t in [0,.1,.05,.025,.0125]:
        U=propagate(H,t)
        def wait(R):return U@R@U.conj().T if t else -1j*(H@R-R@H)
        value=0.
        for w,V in filt(3,5):
            for a,M in masks:
                for b,W in filt(10,12):
                    out=wait(wait(wait(wait(A)*V)*M)*W)
                    value+=w*a*b*np.vdot(B,out).real
        if t:rates.append(value/t**4)
        else:close(value,-4)
    # The four factors are a launch, two commuting exchange routes and a return.
    assert abs(rates[-1]+4)<.03
    print('144 mask settings per wait, fourth coefficient expected -4, estimates',*('%.7f'%x for x in rates))


def ranges():
    # The Y has no triangles. Range one therefore requires a common hopping
    # on every edge across all spectator patterns, up to configuration phases.
    n=4;links={3:2,5:sqrt(1.5),9:sqrt(1.5)}
    rng=np.random.default_rng(823)
    def check(fermion):
        passes=[]
        for k in range(1,n):
            S=sector(n,k)
            M=build(S,links,fermion)
            g=np.exp(4j*rng.normal(size=len(S)))
            H=g[:,None]*M*g.conj()[None,:]
            passes.append(align(build(S,links),H))
        return passes
    b=check(False);f=check(True)
    assert b==[True,True,True] and f==[True,False,True]
    print('Range one across Y fillings, hard-core bosons',b,'fermions',f)
    # Test the diagonal criterion on a five-site path. Each of the arbitrary
    # per-sector offsets must leave the same minimum range.
    n=5
    def rngV(V):
        a=V.copy()
        for i in range(n):
            for x in range(1<<n):
                if x>>i&1:a[x]-=a[x^(1<<i)]
        for r in range(n):
            outside=[set() for _ in range(n+1)]
            for x,c in enumerate(a):
                sites=[i for i in range(n) if (x>>i)&1]
                if sites and sites[-1]-sites[0]>r:
                    outside[len(sites)].add(c)
            if max(map(len,outside))<=1:return r
    for _ in range(30):
        offset=rng.integers(-10,11,size=n+1)
        V=[int(offset[x.bit_count()])+2*int(x&3==3) for x in range(1<<n)]
        assert rngV(V)==1
        W=[a+int(x&17==17) for x,a in enumerate(V)]
        # A unique far pair can be removed by shifting every pair. The
        # remaining diagonal range is three, although the path has length four.
        assert rngV(W)==3
    print('Diagonal path examples, 30 sector shifts each, minimum ranges 1 and 3')

if __name__=='__main__':
    run()
    star()
    classes()
    instrument()
    ranges()
