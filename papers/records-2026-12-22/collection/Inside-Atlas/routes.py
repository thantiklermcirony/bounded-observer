"""Independent and exact checks of the graph and randomized protocol."""
import itertools as it
from fractions import Fraction as F
import numpy as np
from tolerance import I,X,Y,Z,kron
from calibrate import adj,gram,unit
if not __debug__: raise RuntimeError('Enable assertions')
n=3
P=[I,X,Y,Z]
labels=list(it.product(range(4),repeat=n))
mask=np.array([sum(2**j for j,v in enumerate(l) if v) for l in labels])
pauli=np.stack([kron(*(P[j] for j in l)) for l in labels])
def gate(a,b,kind):
    G=np.zeros((8,8))
    for r in range(8):
        s=r
        if kind=='N' and r&(4>>a): s^=4>>b
        G[s,r]=-1 if kind=='Z' and r&(4>>a) and r&(4>>b) else 1
    return G
A=gate(1,2,'N')@gate(0,2,'Z')@gate(0,1,'N')
B=gate(1,2,'Z')@gate(0,2,'Z')@gate(0,1,'Z')
C=gate(1,2,'Z')@gate(0,1,'Z')

def transfer(W):
    R=gram(pauli,adj(W,pauli))
    assert np.max(abs(R.imag))<1e-12
    assert np.max(abs(R.T@R-np.eye(64)))<1e-12
    return R.real
def matrix(R,exact):
    out=np.full((8,8),F(0),dtype=object) if exact else np.zeros((8,8))
    if exact:
        assert abs(R-R.round()).max()<1e-12
        for j,i in enumerate(abs(R).argmax(axis=0)):
            out[mask[i],mask[j]]+=F(1,3**int(mask[j]).bit_count())
    else:
        for b,a in it.product(range(8),repeat=2):
            out[b,a]=np.sum(R[np.ix_(mask==b,mask==a)]**2)/3**a.bit_count()
    return out
def presence(v,b):
    return sum(v[s] for s in range(8) if s&(1<<b))
def binary(v,a):
    return sum(F(2,3*3**s.bit_count())*v[s] for s in range(8) if s&(1<<a))
def run(W,exact=True):
    R=transfer(W)
    K,T=matrix(R,exact),matrix(R.T,exact)
    E=np.array([[presence(K[:,1<<a],b) for a in range(3)] for b in range(3)])
    if exact: assert np.array_equal(E,np.array([[F(1) if a==b else F(2,3) for a in range(3)] for b in range(3)]))
    for s in range(8):
        for b in range(3):
            p=sum(T[t,1<<b]*F(3,4)*(1-F(-1,3)**(s&t).bit_count()) for t in range(8))
            assert abs(p-presence(K[:,s],b))<2e-12
            assert abs(K[:,s].sum()-1)<2e-12
    wf=np.asarray(E,float)
    for a in range(3):
        lower=wf[:,a]
        upper=wf[:,a]
        state=K[:,1<<a]
        for k in range(1,6):
            actual=np.array([float(presence(state,b)) for b in range(3)])
            assert np.min(actual-lower)>-2e-12 and np.max(actual-upper)<2e-12
            state=K@state
            lower=2/3*(wf*lower).max(axis=1)
            upper=wf@upper
    return [presence(K[:,1],1),presence((K@K)[:,1],1),binary(T[:,2],0),binary((T@T)[:,2],0)]

def explicit():
    plus=np.array([1,1j])/np.sqrt(2)
    blank=np.array([1,0])
    v=kron(blank,plus,plus)
    H=(X+Z)/np.sqrt(2)
    for U in [C@C,C@kron(I,H,I)@C]:
        probs=[]
        for g in [I,X]:
            u=U@kron(g,I,I)@v
            probs.append(float((u.conj()@kron(I,I,(I+X)/2)@u).real))
        print('P(+X at site 2), skip / flip: %.6f %.6f'%tuple(probs))
        if np.allclose(U,np.eye(8)):assert np.allclose(probs,[.5,.5])
        else:assert np.allclose(probs,[1,0])
    # With no intervention the free line alternates between C and I.
    assert np.array_equal(C@C,np.eye(8))
    assert np.max(abs(transfer(C)[np.ix_((mask&4)!=0,mask==1)]))<1e-14

def independent():
    # Independent brute force check using the ideal four-shot protocol.
    # Sample the exact conditional probabilities, keeping the inputs paired.
    rng=np.random.default_rng(4445292)
    axes=[np.linalg.eigh(a)[1][:,j] for a in P[1:] for j in [0,1]]
    H=(X+Z)/np.sqrt(2)
    S=np.diag([1,1j])
    group=[I]
    for u in group:
        for G in (H,S):
            v=G@u
            if not any(abs(np.trace(u0.conj().T@v))>2-1e-10 for u0 in group):
                group.append(v)
    assert len(group)==24
    group=np.stack(group)
    def draw(pool,N):
        s=[pool[rng.integers(len(pool),size=N)] for _ in range(3)]
        return np.einsum('nij,nkl,nop->nikojlp',*s).reshape(N,8,-1)
    N=4096
    for name,W in [('A',A),('B',B),('dense',unit(8))]:
        predicted=float(run(W,name!='dense')[3])
        vals=[]
        for _ in range(10):
            inp=draw(np.asarray(axes)[:,:,None],N)
            inp=np.concatenate([inp,kron(X,I,I)@inp],axis=-1)
            for _ in range(2):
                inp=W@draw(group,N)@inp
            read=np.stack([kron(I,(I+a)/2,I) for a in P[1:]])[rng.integers(3,size=N)]
            probs=(inp.conj().transpose(0,2,1)@read@inp).real.diagonal(axis1=1,axis2=2)
            obs=(rng.random((2,N,2))<probs).astype(int)
            vals.append(np.column_stack([(probs[:,1]-probs[:,0])**2,np.prod(obs[:,:,1]-obs[:,:,0],axis=0)]))
        data=np.vstack(vals)
        sampled=data.mean(axis=0)
        assert np.all(abs(predicted-sampled)<6*data.std(axis=0)/np.sqrt(len(data))+1e-12)
        print('%s   %.7f   %.7f   %.7f'%(name,predicted,*sampled))

if __name__=='__main__':
    explicit()
    for name,U,ans in [('A',A,[F(2,3),F(56,81),F(8,243),F(232,6561)]),
                       ('B',B,[F(2,3),F(64,81),F(4,243),F(64,2187)])]:
        observed=run(U)
        assert observed==ans
        print(name,*(str(z) for z in observed))
    for _ in range(25):run(unit(8),False)
    print('25 dense pulses passed all support and path bounds through tick 5.')
    print('40960 settings each. Two-tick squared contrast from site 0 to 1.')
    print('    predicted   exact-sample   four-shot')
    independent()
