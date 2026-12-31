"""Seven physical cells, 21 registers. Contract moments on product records."""
import numpy as np
from itertools import combinations,product,permutations
from dynamics import controlled, local, proj, word, embed, tensor, I, D
rng=np.random.default_rng(357)
def same(x,y=0):
    assert np.max(np.abs(np.asarray(x)-np.asarray(y)))<2.e-9
def lines(n,steps):
    return [tuple((j+s)%n for s in steps) for j in range(n)]
def layout():
    for n in range(3,12):
        valid=[]
        for a,b in permutations(range(1,n),2):
            C=lines(n,(0,a,b))
            pairs=[tuple(sorted(e)) for t in C for e in combinations(t,2)]
            if len(set(pairs))==3*n:valid.append((a,b))
        if n<7:assert not valid
        else:assert (1,3) in valid
        if n==7:print('Ordered seven-cell cyclic layouts',len(valid))
    assert len(set(frozenset(p) for r in lines(7,(0,1,3)) for p in combinations(r,2)))==21
    print('21 distinct pairs. No cyclic layout with pair uniqueness at size 3 to 6.')

def rand():
    u=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3))
    return np.linalg.qr(u)[0]
def traceless():
    u=rand()
    t=rng.normal(size=3)
    return u@np.diag(t-t.mean())@u.conj().T
def state(s,q):
    w=np.exp(2j*np.pi/3)
    return sum(w**(i*q)*word((i,(i+s)%3,(i-s)%3)) for i in D)/np.sqrt(3)
def test(n,step,terms,states):
    cell=lines(n,step)
    vals=[]
    # Terms are products at one cell, identities indicated by None.
    fields=[[np.zeros_like(I) for i in D] for _ in cell]
    W=[np.zeros((27,27),complex) for _ in cell]
    for j,h,scale in terms:
        acts={}
        for a,x in enumerate(h):
            if x is None:continue
            logical=cell[j][a]
            assert logical not in acts
            acts[logical]=embed(x,a)
        if len(acts)==1:
            a=next(i for i,x in enumerate(h) if x is not None)
            fields[cell[j][a]][a]+=scale*h[a]
        elif len(acts)>1:
            W[j]+=scale*tensor([I if x is None else x for x in h])
        vals.append((scale,{g:m@states[g] for g,m in acts.items()}))
    def overlap(A,B):
        # Direct contraction of every term pair, including terms on disjoint cells.
        (a,U),(b,V)=A,B
        p=complex(a).conjugate()*b
        for g in sorted(set(U)|set(V)):
            p*=np.vdot(U.get(g,states[g]),V.get(g,states[g]))
        return p
    empty=(1,{})
    mean=sum(overlap(empty,x) for x in vals)
    second=sum(overlap(x,y) for x in vals for y in vals)
    direct=second-abs(mean)**2
    one=sum(np.linalg.norm(local(F)@v)**2-abs(np.vdot(v,local(F)@v))**2
            for F,v in zip(fields,states))
    many=sum(np.linalg.norm(w)**2/27 for w in W)
    return direct,one,many

def random_checks():
    for run in range(13):
        states=[tensor([rand(),rand(),rand()])@state(1+i%2,i%3) for i in range(7)]
        terms=[]
        for j in range(7):
            for a in range(1,8):
                for _ in range(2):
                    h=tuple(traceless() if a&(1<<i) else None for i in D)
                    terms.append((j,h,rng.uniform(-2,2)))
            terms.append((j,(None,None,None),rng.normal()))
        direct,one,many=test(7,(0,1,3),terms,states)
        same(direct,one+many)
    print('13 random seven-cell Hamiltonians, 105 terms each. Direct contractions agree.')
    Z=np.diag([-1.,0.,1.])
    for n in (3,5,6,7):
        states=[state(1,0) for _ in range(n)]
        # Identical diagonal observables on a logical alphabet index.
        A,B,C=[np.roll(np.roll(Z,i,axis=0),i,axis=1) for i in D]
        terms=[t for j in range(n) for t in [(j,(A,B,None),1),(j,(None,B,C),-1)]]
        direct,one,many=test(n,(0,1,2),terms,states)
        same(direct)
        assert many>1
        if n==7:
            direct,one,many=test(n,(0,1,3),terms,states)
            same(direct,many)
            print('Repeated-pair layout conceals an interaction. Seven distinct lines give %.9f.'%many)

def impostor():
    fields=[np.diag(x).astype(complex) for x in [(-4,1,3),(-6,1,5),(10,-2,-8)]]
    W=sum(controlled(fields[x],x,y) for x,y in permutations(D,2))
    H=local(fields)+W
    for q,s in product(D,(1,2)):same(H@state(s,q))
    # Diagonal control. Compute the 2187 Born weights without the variance theorem.
    h=H.diagonal().real.reshape((3,)*3)
    F=local(fields)
    assert np.max(abs(H-np.diag(H.diagonal())))==0
    for s in (1,2):
        energies=[]
        for k in product(D,repeat=7):
            energies.append(sum(h[k[j],(k[(j+1)%7]+s)%3,(k[(j+3)%7]-s)%3] for j in range(7)))
        sig=np.var(energies)
        one=np.linalg.norm(F@state(s,0))**2
        many=np.linalg.norm(W)**2/27
        same(sig,7*(one+many))
        t=.001
        loss=1-abs(np.exp(-1j*t*np.array(energies)).mean())**2
        assert sig>0 and 0<loss<=sig*t*t+1.e-12
        print('Order %d. Home variance 0, crossed variance %.6f, return loss at .001 = %.9f'%(s,sig,loss))
    for n in [3,7]:
        # Inter-cell coupling beyond the hypothesis can vanish on all balanced words.
        for k in product(D,repeat=n):
            assert sum(sum([-3,1,2][(r+i)%3] for i in D) for r in k)==0
    print('Collective squared charge counterexample passed.')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions.')
    layout()
    random_checks()
    impostor()
