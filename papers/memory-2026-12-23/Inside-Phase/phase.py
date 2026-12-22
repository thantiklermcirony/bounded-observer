"""The R20 contact with no random pairing and no dephasing during evolution."""
from itertools import combinations,product
from math import comb,sqrt
import numpy as np

if not __debug__:raise RuntimeError('Keep assertions enabled')

def check(x,y,atol=2.e-11):
    np.testing.assert_allclose(x,y,rtol=atol,atol=atol)
def graph(n,edges):
    near=[[] for _ in range(n)]
    for i,j in edges:
        near[i].append(j)
        near[j].append(i)
    colour={0:1}
    queue=[0]
    two=True
    for i in queue:
        for j in near[i]:
            if j in colour:two &= colour[j]!=colour[i]
            else:colour[j]=-colour[i];queue.append(j)
    return len(queue)==n,two
def moves(n,k,edges):
    states=list(combinations(range(n),k))
    num={x:i for i,x in enumerate(states)}
    pairs=[]
    for i,j in edges:
        for r in combinations(sorted(set(range(n))-{i,j}),k-1):
            pairs.append((num[tuple(sorted(r+(i,)))],num[tuple(sorted(r+(j,)))]))
    return states,pairs
def gram(n,pairs,sign):
    b=np.zeros((len(pairs),n))
    for i,(s,t) in enumerate(pairs):b[i,s]=1;b[i,t]=sign
    return b.T@b/2
def networks():
    total=count=0
    for n in range(2,6):
        all_edges=list(combinations(range(n),2))
        for mask in range(1<<len(all_edges)):
            edges=[e for j,e in enumerate(all_edges) if (mask>>j)&1]
            connected,two=graph(n,edges)
            if not connected:continue
            count+=1
            for k in range(1,n):
                states,pairs=moves(n,k,edges)
                assert graph(len(states),pairs)==(True,two)
                eig=np.linalg.eigvalsh(gram(len(states),pairs,1))
                assert (abs(eig)<1.e-9).sum()==int(two)
                total+=1
    print(count,'connected labelled graphs on 2 to 5 vertices,',total,'nontrivial charge choices checked')
    for n in range(2,10):
        for k in range(1,n):
            states,pairs=moves(n,k,list(combinations(range(n),2)))
            g=gram(len(states),pairs,1)
            check(np.linalg.eigvalsh(g)[0],(k*(n-k)-min(k,n-k))/2)
    print('All-to-all lower bound attained in every nontrivial sector through n=9')

def model(n,k,edges,s):
    labels=[w for w in product(range(3),repeat=n) if sum(w)==2*k]
    num={w:i for i,w in enumerate(labels)}
    H=np.zeros((len(labels),len(labels)))
    # Direct construction in the entire conserved sector, independent of the token graph.
    for col,w in enumerate(labels):
        for i,j in edges:
            if (w[i],w[j]) not in [(0,2),(2,0)]:continue
            new=list(w)
            new[i]=new[j]=1
            row=num[tuple(new)]
            H[col,row]=H[row,col]=(1 if w[i]==2 else s)/sqrt(2)
    st,pairs=moves(n,k,edges)
    keep=[num[tuple(2*int(i in x) for i in range(n))] for x in st]
    check(H[:,keep].T@H[:,keep],gram(len(st),pairs,s))
    m=np.array([w.count(1)/n for w in labels])
    return H,m,keep,st
def run():
    n=6;k=3
    ring=[(i,(i+1)%n) for i in range(n)]
    for name,edges in [('ring',ring),('ring+chord',ring+[(0,2)])]:
        for s in [1,-1]:
            H,m,I,st=model(n,k,edges,s)
            a=np.array([(-1.)**sum(w) for w in st])/sqrt(comb(n,k))
            b=np.ones(len(st))/sqrt(comb(n,k))
            mix=np.eye(len(st))/len(st)
            states=[np.outer(a,a),mix,np.outer(b,b)]
            for rho in states:check(np.diag(rho),np.diag(mix))
            def read(A):return np.array([np.trace(rho@A).real for rho in states])
            U=H[:,I]
            curvature=2*read(U.T@(m[:,None]*U))
            ref={'ring':{1:[0,1.2,2.4],-1:[2.4,1.2,0]},
                 'ring+chord':{1:[.4,1.4,2.8],-1:[2.4,1.4,0]}}
            check(curvature,ref[name][s])
            E,Q=np.linalg.eigh(H)
            print('%-10s sign %+d   columns: staggered, incoherent, uniform'%(name,s))
            print('second derivative at 0:',' '.join('%.8f'%z for z in np.abs(curvature)))
            for t in [.25,.5,1.]:
                A=(Q*np.exp(-1j*E*t))@Q.T[:,I]
                v=read(A.conj().T@(m[:,None]*A))
                if name=='ring' and s==1:check(v[0],0.)
                if s==-1:check(v[-1],0.)
                print('middle fraction t=%.2f:'%t,' '.join('%.8f'%z for z in abs(v)))
if __name__=='__main__':
    networks()
    run()
