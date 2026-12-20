"""Build verified *proposed* schedule blocks. No hardware operations.
Row A[u,v] is an edge from previous u to current v in the circular list."""
from pathlib import Path
import sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'main'))
from common import *
from geometry import fit,score,pred
from scipy.optimize import linprog

def paired(rng):
    # Randomly pair exact labels with the same ideal probability.
    return [pair for level in np.unique(p) for pair in rng.permutation(np.flatnonzero(p==level)).reshape(-1,2)]
def matrix(rng,mode):
    U=paired(rng);V=paired(rng);A=np.zeros((20,20),int)
    # Each 2x2 subblock is a permutation matrix for neutral schedules.
    for a,b in U:
        for d,e in V:
            if rng.integers(2):d,e=e,d
            A[a,d]=A[b,e]=1
    if mode=='challenge':
        A[:,c==1]=hi[:,None]
        A[:,c==-1]=1-hi[:,None]
    assert np.all(A.sum(0)==10) and np.all(A.sum(1)==10)
    assert np.all(A@hi==5)
    return A

def euler(rng,A):
    # Mark each allowed edge b->c with the bit of the preceding label a.
    # Outgoing high marks from b = high incoming edges to b.
    # Incoming high marks to c = 5. The constraint matrix is bipartite.
    u,v=np.where(A)
    I=np.eye(20);want=hi@A
    M=np.vstack([I[u].T,I[v].T])
    sol=linprog(rng.uniform(size=len(u)),A_eq=M,b_eq=np.r_[want,np.full(20,5)],bounds=(0,1),method='highs')
    assert sol.success and np.allclose(sol.x,sol.x.round(),atol=1e-8)
    h=sol.x.round().astype(int)
    # Lift each vertex from label b to (b, preceding bit).
    G=[[] for _ in range(40)]
    for a,b,d in zip(u,v,h):G[2*a+d].append(2*b+int(hi[a]))
    for pool0 in G:rng.shuffle(pool0)
    start=rng.choice([k for k,g in enumerate(G) if len(g)])
    stack=[start];path=[]
    while stack:
        if G[stack[-1]]:stack.append(G[stack[-1]].pop())
        else:path.append(stack.pop())
    if len(path)!=201:return None
    assert path[0]==path[-1]
    x=np.array(path[::-1][:-1])//2
    assert np.array_equal(trans(x),A)
    return x
def trans(x):
    m=np.zeros((20,20),int)
    np.add.at(m,(np.roll(x,1),x),1)
    return m
def pair(rng,mode):
    for _ in range(50):
        m=matrix(rng,mode)
        x=euler(rng,m);y=euler(rng,1-m)
        if x is not None and y is not None:return (x,y)
    raise RuntimeError('no connected pair')
def schedules(seed=20261218):
    rng=np.random.default_rng(seed)
    return dict(zip(['balanced_A','balanced_B','plus','minus'],[*pair(rng,'neutral'),*pair(rng,'challenge')]))
def validate(X):
    for k,x in X.items():
        assert len(x)==200 and np.all(np.bincount(x)==10)
        A=trans(x);assert A.max()==1
        pol={'plus':1,'minus':-1}.get(k,0)
        assert np.array_equal(hi@A,5+5*pol*c)
        assert np.array_equal(A@hi,np.full(20,5))
        assert np.array_equal(np.bincount(x,np.roll(hi[x],2)),np.full(20,5))
        assert np.allclose(A@p,6) # same mean next ideal probability for all
        if not pol:
            for z in np.unique(p):
                assert np.all((p==z)@A==sum(p==z)/2)
                assert np.all(A@(p==z)==sum(p==z)/2)
        else:
            assert np.allclose(p@A/10,p.mean()+pol*(p[hi==1].mean()-p.mean())*c)
    assert np.all(trans(X['plus'])+trans(X['minus'])==1)
    assert np.all(trans(X['balanced_A'])+trans(X['balanced_B'])==1)

def main():
    X=schedules();validate(X)
    y=pd.DataFrame(X);y.index.name='position_0_based';y.to_csv(here/'proposed_lists.csv')
    rows=[];traces=[]
    x0,y0=q81();a,b,d=fit(x0,y0)
    g=p[hi==1].mean()-p.mean()
    assert a-.6*d>=0 and a+b+.4*d<=1
    print('archive scale only',a,b,d,g,1e5*g*d*b**3)
    for k,x in X.items():
        s=trans(x)
        pol={'plus':1,'minus':-1}.get(k,0)
        w,lin=pred(x[None,:],a,b,d)
        assert np.allclose(w,pol*g*d*b**3*1e5,atol=1e-8)
        rows.append(dict(schedule=k,score=score(x[None,:])[0],synthetic_W=w[0],analytical_W=lin[0],distinct_pairs=np.count_nonzero(s)))
        for j in range(20):
            traces.append(dict(schedule=k,target=j,incoming_high=int(hi@s[:,j]),outgoing_high=int(s[j]@hi),high_two_back=int(np.roll(hi[x],2)[x==j].sum()),incoming_mean=p@s[:,j]/10,outgoing_mean=s[j]@p/10))
    print(dump(rows,here/'model_example.csv'));dump(traces,here/'checks.csv')
    # Synthetic operation: each predecessor selects a bounded detector offset.
    # Each fixed history is affine on the ideal table and has zero determinant.
    response=a+b*p[None,:]+d*(p[:,None]-p.mean())
    assert response.min()>0 and response.max()<1 and np.max(abs(W(response)))<1e-8
    for k,x in X.items():
        t=pool(x,response[np.roll(x,1),x]);assert abs(W(t)-next(row['analytical_W'] for row in rows if row['schedule']==k))<1e-8
    # Independent cyclic row checks using only the exported schedules.
    r=pd.read_csv(here/'proposed_lists.csv',index_col=0)
    validate({k:r[k].values for k in r})
if __name__=='__main__':main()
