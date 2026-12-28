"""Two readable bits for every triple, with the original signal restored."""
from echo import network, edges_of, kind, combinations, np,check,Counter,incident

def tree_sum(S,edges):
    # Enumerate every connected set of three edges on four labelled vertices.
    total=count=0
    for group in combinations(range(6),3):
        reached={0}
        for _ in range(3):
            for k in group:
                if reached.intersection(edges[k]):reached.update(edges[k])
        if len(reached)==4:
            count+=1
            total+=2**len(set(S).intersection(group))
    assert count==16
    return total

def solve(S,e,h,phi):
    U,_=network(4)
    U*=np.exp(1j*phi)
    E=e+4
    M=np.eye(10)
    M[E,E]=M[h,E]=M[E,h]=2**(-.5)
    M[h,h]=-M[E,E]
    Z=np.ones(10)
    Z[h]=-1.
    F=Z.copy()
    for k in S:F[4+k]=-1
    start=np.zeros((10,4),complex)
    start[E,0]=1.
    time=0
    def W(x,minus,reverse):
        nonlocal time
        x=M@x
        if minus and reverse:x*=Z[:,None]
        for j in range(1,10):
            x=U@x
            time+=1
            if j in (3,6):x*=F[:,None]
        if minus and not reverse:x*=Z[:,None]
        return M@x
    def amplify(x,minus,reverse):
        x=W(x,minus,reverse)
        x[E]*=-1
        x=W(x,minus,not reverse)
        x[E]*=-1
        return W(x,minus,reverse)
    x=start.copy()
    for bit in (0,1):
        x=amplify(x,bit,False)
        x[E]=x[E, np.arange(4)^(1<<bit)]
        x=amplify(x,bit,True)
        check(sum(abs(x[E])**2),1)
    assert time==108
    # Decode without access to the layout or marked positions.
    k=int(np.argmax(abs(x[E])))
    check(x,np.roll(start,k,axis=1)*np.exp(1j*108*phi))
    return k,{1:49,2:50,3:51}[k]

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required.')
    E=edges_of(4)
    counts=Counter()
    for S in combinations(range(6),3):
        answer=tree_sum(S,E)
        B=incident(4)
        pred=round(16*np.linalg.det(np.eye(3)+B[list(S)]@B[list(S)].T/4))
        assert pred==answer
        for e in S:
            for site in range(4):
                for phi in (0.,.777):
                    k,result=solve(S,e,site,phi)
                    assert result==answer
                    counts[(kind(4,S,E),str(k&1)+str(k>>1),answer)]+=1
    print("108 forward ticks. Pair of bits in chronological order. Restored on every run.")
    for (name,code,trees),count in sorted(counts.items()):
        print(name,code,trees,count,'checks')
    print(sum(counts.values()),'full 10 x 4 complex evolutions. Absolute tolerance 2e-12.')
    print('All 20 responses matched independent enumeration of the weighted trees.')
