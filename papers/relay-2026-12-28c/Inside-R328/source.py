"""Exact reversible writers with and without a path from source to reader."""
from itertools import product
from math import log2

def prefixes(blocked,j):
    return sorted(set(range(j))-set(blocked))
def code(x,which):return tuple(x[i] for i in which)
def price(ns,blocked):
    return sum(n*2**(len(blocked)+len(prefixes(blocked,j))) for j,n in enumerate(ns))
def histories(ns,blocked):
    K=len(ns)-1
    z=tuple(sorted(blocked))
    a=tuple(i for i in range(K) if i not in z)
    assert len(a)+len(z)==K
    words=list(product(range(2),repeat=K))
    T=price(ns,blocked)
    labels=[]
    for j,n in enumerate(ns):
        for b in product(range(2),repeat=len(z)):
            for u in product(range(2),repeat=len(prefixes(z,j))):
                labels.extend((j,t,b,u) for t in range(n))
    assert len(labels)==T
    def read(label):
        j,t,b,u=label
        index=dict(zip(z,b))
        index.update(zip(prefixes(z,j),u))
        return j,tuple(index[i] for i in range(j))
    steps={}
    for v in product(range(2),repeat=len(a)):
        move=dict(zip(labels,labels))
        for b in product(range(2),repeat=len(z)):
            path=[(j,t,b,v[:len(prefixes(z,j))]) for j,n in enumerate(ns) for t in range(n)]
            move.update(zip(path,path[1:]+path[:1]))
        assert set(move.values())==set(labels)
        steps[v]=move
    flips=[0]*K
    L=sum(ns)
    traces=[]
    for x in words:
        launch=(0,0,code(x,z),())
        step=steps[code(x,a)]
        val=launch
        observed=[]
        for j,n in enumerate(ns):
            for _ in range(n):
                assert read(val)==(j,x[:j])
                observed.append(read(val))
                val=step[val]
        assert val==launch and len(observed)==L
        traces.append(observed)
        for bit in range(K):
            y=tuple(w^(i==bit) for i,w in enumerate(x))
            val=launch
            for _ in range(L-1):
                val=steps[code(y,a)][val]
            new=read(val)[1]
            assert new==(x if bit in z else y)
            flips[bit]+=int(new[bit]!=x[bit])
    assert all(v in (0,len(words)) for v in flips)
    for j in range(K+1):
        v=next(label for label in labels if label[0]==j)
        assert sum(x[:j]==read(v)[1] for x in words)*2**j==len(words)
    return T,[v//len(words) for v in flips],traces
def run():
    total=0
    for K in range(1,6):
        for ns in [[1]*(K+1),[1+(i%3) for i in range(K+1)]]:
            ref=None
            for pattern in product(range(2),repeat=K):
                blocked=[i for i,bit in enumerate(pattern) if bit]
                T,f,t=histories(ns,blocked)
                assert T>=price(ns,[]) and T<=sum(ns)*2**K
                if ref is None:ref=t
                assert t==ref
                total+=1
    print(total,"access patterns and schedules. Same visible ages and words, distinct flip tests.")
    ns=[6]*7
    print("blocked source positions (1-based), states on reader side, deficit bits, copied flips")
    ref=None
    for missing in [[],[0],[5],[0,2,4],list(range(6))]:
        T,f,t=histories(ns,missing)
        if ref is None:ref=t
        assert t==ref
        print([j+1 for j in missing],T,"%.8f"%log2(T),f)
    print("Uniform-source chance that an unconditioned 6-letter display matches all bits: 1/64.")
    from math import lcm
    a,b=price(ns,[]),price(ns,list(range(6)))
    print("At common reader dimension",lcm(a,b),"spectator sizes",lcm(a,b)//a,lcm(a,b)//b)
    print("Extra bits with no source access %.8f"%log2(b/a))
    def kl(u,v):
        if u<=v:return 0.
        return u*log2(u/v)+(1-u)*log2((1-u)/(1-v))
    for e in [0.0001,.001,.005,.01,.02]:
        print("Error sum %.4f. No-access lower bound %.6f bits"%(e,kl(1-4*e,1/b)))
if __name__=="__main__":run()
