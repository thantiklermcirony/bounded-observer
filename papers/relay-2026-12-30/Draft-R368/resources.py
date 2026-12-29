"""R368: exact pointer widths and coherent all-plus tallies. NumPy, no data files."""
from collections import defaultdict
from itertools import product
from math import comb, log2
import numpy as np

def width(k,m):
    return (m+k)*m**(k-1)

def layer(m,t,state,x):
    j,passed=state
    alive=passed and x==1
    if (t+1)%m==0:
        return j+int(alive),True
    return j,alive

def machine(k,m):
    """Make two permutations per slot using injections for each sign."""
    src={(0,True):[0]}
    data=[]
    for t in range(k*m):
        into=defaultdict(lambda:[[],[]])
        for s,cells in src.items():
            for x in (0,1):
                into[layer(m,t,s,x)][x].extend(cells)
        dest={}
        begin=0
        injections=[{},{}]
        for s,inc in sorted(into.items()):
            n=max(map(len,inc))
            dest[s]=list(range(begin,begin+n))
            begin+=n
            for x in (0,1):
                injections[x].update(zip(inc[x],dest[s]))
        data.append(injections)
        src=dest
    d=sum(map(len,src.values()))
    assert d==width(k,m)
    for (j,_),cells in src.items():
        assert len(cells)==sum(comb(k,i)*(m-1)**(k-i) for i in range(j,k+1))
    perms=[]
    for slot in data:
        pair=[]
        for injection in slot:
            vals=[injection[i] for i in range(len(injection))]
            vals+=sorted(set(range(d))-set(vals))
            assert sorted(vals)==list(range(d))
            pair.append(vals)
        perms.append(np.array(pair))
    label=np.zeros(d,int)
    for (j,_),cells in src.items():
        label[cells]=j
    return perms,label

def words(k,m):
    P,label=machine(k,m)
    reached=set()
    for w in product((0,1),repeat=k*m):
        a=0
        for slot,b in zip(P,w):
            a=slot[b,a]
        assert label[a]==sum(all(w[i:i+m]) for i in range(0,len(w),m))
        reached.add(a)
    assert len(reached)==len(label)
    return 2**(k*m)

def decoder(k,m):
    # Build selected prefixes and verify binary questions in the entropy proof.
    src={(0,True):[()]}
    choices=[]
    for t in range(k*m):
        into=defaultdict(lambda:[[],[]])
        for state,ws in src.items():
            for x in (0,1):
                into[layer(m,t,state,x)][x].append((state,ws))
        dest={}
        pick={}
        for state,incoming in into.items():
            x=max((0,1),key=lambda y:sum(len(h) for _,h in incoming[y]))
            entries=incoming[x]
            pick[state]=(x,entries)
            dest[state]=[w+(x,) for _,ws in entries for w in ws]
            assert len(entries)<=2
            if t%m==0:
                assert len(entries)==1
            if len(entries)>1:
                # A constant completion distinguishes the two old classes.
                def counts(ws,b):
                    result=set()
                    for w in ws:
                        z=w+(b,)*(k*m-len(w))
                        result.add(sum(all(z[i:i+m]) for i in range(0,len(z),m)))
                    return result
                assert any(counts(entries[0][1],b).isdisjoint(counts(entries[1][1],b)) for b in (0,1))
        choices.append(pick)
        src=dest
    assert sum(map(len,src.values()))==width(k,m)
    for state,ws in src.items():
        for w in ws:
            s=state
            for t in reversed(range(k*m)):
                x,entries=choices[t][s]
                assert w[t]==x
                s,=[p for p,h in entries if w[:t] in h]
            assert s==(0,True)

rng=np.random.default_rng(368)
def unitary(n):
    return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]

def quantum(k,m):
    # Each trial has a root and one hidden qubit, and no later use.
    # The trial systems are allowed to be entangled initially.
    perms,label=machine(k,m)
    h=4**k
    I=np.eye(4)
    psi=unitary(h)[:,0]
    joint=np.zeros((h,len(label)),complex)
    joint[:,0]=psi
    effects=[np.ones((1,1))]
    for i in range(k):
        K=I
        for t in range(m):
            P=unitary(2)[:,0]
            P=np.kron(np.outer(P,P.conj()),np.eye(2))
            U=unitary(4)
            K=P@U@K
            nxt=np.zeros_like(joint)
            for x,R in enumerate((I-P,P)):
                mat=np.kron(np.kron(np.eye(4**i),R@U),np.eye(4**(k-1-i)))
                nxt[:,perms[m*i+t][x]]=nxt[:,perms[m*i+t][x]]+mat@joint
            joint=nxt
        E=K.conj().T@K
        add=[np.zeros((4**(i+1),)*2,complex) for _ in range(i+2)]
        for j,F in enumerate(effects):
            add[j]+=np.kron(F,I-E)
            add[j+1]+=np.kron(F,E)
        effects=add
    full=np.array([np.vdot(psi,E@psi).real for E in effects])
    tally=np.bincount(label,weights=np.sum(abs(joint)**2,axis=0),minlength=k+1)
    assert np.allclose(tally,full,atol=1e-12,rtol=0) and abs(sum(tally)-1)<1e-12
    return tally

def counterexample():
    # One coherent root reused across three nominally separate one-slot trials.
    perms,label=machine(3,1)
    H=np.array([[1.,1.],[1.,-1.]])/np.sqrt(2)
    a=np.zeros((2,4))
    a[0,0]=1
    for perm in perms:
        a=H@a
        b=np.zeros_like(a)
        for x in range(2):
            b[x,perm[x]]=a[x]
        a=b
    actual=np.bincount(label,weights=(a*a).sum(axis=0))
    expected=np.array([1,3,3,1])/8
    assert np.allclose(actual,np.array([1,5,1,1])/8)
    print('Reused coherent root, plus = 1. Tally',actual,'individual readings',expected)

def binary_entropy(x):
    return -x*log2(x)-(1-x)*log2(1-x)

if __name__=='__main__':
    tests=[(k,m) for k in range(1,6) for m in range(1,6) if k*m<=15]
    print('Exact permutations:',len(tests),'cases,',sum(words(k,m) for k,m in tests),'words')
    for k,m in tests:
        decoder(k,m)
    print('Reverse code and distinguishing continuations passed in all cases')
    for k,m in ((2,3),(3,3),(3,1)):
        print('k=%d m=%d: width %d, entangled input tally'%(k,m,width(k,m)),quantum(k,m).round(7))
    counterexample()
    for k in (1,2,10,1000):
        r=width(k,3)
        assert r==3**k+k*3**(k-1)
        robust=log2(r)-(2*k+1)*binary_entropy(.01)-.01*log2(k)
        print('Three reads, k=%d: clean bits %.6f, 1%% lower bound %.6f'%(k,log2(r),robust))
    k=1000
    exact=width(k,3)**512*width(k,2)**3
    raw=(512*3+3*2)*k
    flags=(512*2+3*log2(3))*k
    print('Illustrative R367 table, 1000 trials per setting, known tracial baseline')
    print('Count labels %.6f bits, clean detector %.6f bits (%d qubits)'%
          (515*log2(k+1),log2(exact),(exact-1).bit_length()))
    print('Retain each pass flag %.6f bits, retain all signs %d bits'%(flags,raw))
    print('Fresh two-qubit tracial systems %d qubits, zero initial entropy deficit'%(2*515*k))
    print('A separate exact-transfer clock with one link per read and per intervening evolution:')
    q=(512*5+3*3)*k
    print('%d links, %d positions, %.6f bits of initial alignment'%(q,q+1,log2(q+1)))
