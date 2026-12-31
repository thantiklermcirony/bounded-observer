"""Construct each covariant channel explicitly. No SDP solver or fitted data."""
from itertools import permutations, product
from math import sqrt
import numpy as np

def check(x,y):
    np.testing.assert_allclose(x,y,atol=2e-12,rtol=0)
def edge(S,d,n=2):
    return next(([s+i*d for i in range(n)] for s in S if all(s+i*d in S for i in range(n))),None)
def channel(inputs,S,groups):
    # Each group is a single Kraus operator from listed sources to target charges.
    ops=[]
    for group in groups:
        k=np.zeros((len(S),len(inputs)))
        shifts=set()
        for col,target,amp in group:
            k[S.index(target),col]=amp
            shifts.add(inputs[col]-target)
        assert len(shifts)==1
        ops.append(k)
    used=sum((k.T@k for k in ops),np.zeros((len(inputs),len(inputs))))
    for j in range(len(inputs)):
        if used[j,j]<1e-12:
            k=np.zeros((len(S),len(inputs)))
            k[0,j]=1
            ops.append(k)
    check(sum(k.T@k for k in ops),np.eye(len(inputs)))
    return ops

def path(c,S,d):
    seq=edge(S,d,3)
    if seq:return [[(c[i],seq[i],1) for i in range(3)]]
    low,high=edge(S,d)
    return [[(c[0],low,1),(c[1],high,1/sqrt(2))],
            [(c[1],low,1/sqrt(2)),(c[2],high,1)]]

def run(S,order):
    if order[0]=='C' or order[:2]=='BC':
        order=order.translate(str.maketrans('AC','CA'))
    assert order in ['ABC','BAC','ACB']
    a,b,c=order
    G1,G2=edge(S,1),edge(S,2)
    T1,T2=edge(S,1,3),edge(S,2,3)
    if a=='A':
        groups=path([0,1,2],S,1) if G1 else []
    else:
        groups=[[(0,G2[0],1),(2,G2[1],1)]] if G2 else []
    M=channel([0,1,2],S,groups)
    def sid(t,x):
        return S.index(t)*3+x
    s2=[t+x for t in S for x in range(3)]
    groups=[]
    if order=='ABC' and G1:
        source=T1 or G1
        for l,h in zip(source,source[1:]):
            groups.append([(sid(l,2),G1[1],1),(sid(h,0),G1[0],1)])
    if order=='BAC' and G1 and G2:
        for x in [0,1]:
            groups.append([(sid(G2[1],x),G1[1],1),(sid(G2[0],x+1),G1[0],1)])
    if order=='ACB' and G1 and G2:
        low,high=(T2 or G2)[:2]
        if T1:
            groups.extend(path([sid(t,x) for x,t in enumerate(T1)],S,2))
            for i in [0,1]:
                groups.append([(sid(T1[i],1-i),low,1),(sid(T1[i+1],2-i),high,1)])
        else:
            for i in [0,1]:
                groups.append([(sid(G1[0],i),low,1),(sid(G1[1],i+1),high,1)])
    L=channel(s2,S,groups)
    idx=['ABC'.index(j) for j in order]
    mat=[rho.reshape([3]*6).transpose(idx+[i+3 for i in idx]).reshape(27,27) for rho in inputs]
    for maps,r in [(M,9),(L,3)]:
        ks=[np.kron(op,np.eye(r)) for op in maps]
        mat=[sum(k@rho@k.T for k in ks) for rho in mat]
        check([np.trace(x) for x in mat],[1,1])
    delta=mat[1]-mat[0]
    check(delta*np.subtract.outer(s2,s2),0)
    val=np.linalg.eigvalsh(delta)
    achieved=sum(val[val>0])
    if not G1 or (order!='ABC' and not G2):target=0
    elif order=='BAC':target=4
    elif not T1:target=2*sqrt(2)
    elif order=='ABC' or T2:target=4
    else:target=2+sqrt(2)
    check(achieved,target/32)
    return float(achieved)

# Prepare the R538 probability amplitudes, average by E and by C-A.
words=np.array(list(product(range(3),repeat=3)))
amp=np.sqrt(np.array([1,2,1])[words].prod(axis=1)/64)
E=words.sum(axis=1)
offset=words[:,2]-words[:,0]
r1=np.outer(amp,amp)*(E[:,None]==E)*(offset[:,None]==offset)
inputs=[np.diag(amp**2),r1]
check(sum(np.maximum(0,np.linalg.eigvalsh(inputs[1]-inputs[0]))),1/8)
m=0
for mask in range(64):
    S=[0]+[j+1 for j in range(6) if mask>>j&1]
    rows={''.join(k):run(S,''.join(k)) for k in permutations('ABC')}
    m+=len(rows)
    if S in ([0,1],[0,2],[0,1,2],[0,1,3],[0,1,2,4]):
        print("Spectrum",S,"probability gaps"," ".join("%s %.9f"%(k,rows[k]) for k in ['ABC','BAC','ACB']))
print(m,"orders and spectra checked. All Kraus operators have fixed shifts. Completeness and final invariance verified.")
