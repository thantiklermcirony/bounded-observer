"""Reconstruct K=-iH using a black box for mixed derivatives, no supplied graph.
The box computes full matrices. The inverse gets only one real number per call.
"""
from collections import deque
from itertools import combinations
from math import prod,sqrt
import numpy as np

class Oracle:
    def __init__(self,K):
        self.K=K
        self.calls=0
        self.max_order=0
    def __call__(self,walk):
        self.calls+=1
        self.max_order=max(self.max_order,len(walk)-1)
        r=walk[0]
        assert r==walk[-1] and r not in walk[1:-1]
        M=np.zeros_like(self.K)
        M[r,r]=1
        for v in walk[1:]:
            M=self.K@M-M@self.K
            if v!=r:
                z=M[v,r]
                M.fill(0)
                M[v,r]=z;M[r,v]=z.conjugate()
        assert abs(M[r,r].imag)<1e-7
        return M[r,r].real

def path(adj,start,ends):
    q=deque([[start]])
    seen={start}
    while q:
        p=q.popleft()
        if p[-1] in ends:return p
        for v in sorted(adj[p[-1]]):
            if v not in seen:
                seen.add(v);q.append(p+[v])
    raise AssertionError('missing tree path')
def rotated(cycle,x):
    j=cycle.index(x)
    return cycle[j:]+cycle[:j]
def edges(p):
    return list(zip(p,p[1:]))
def recover(n,read):
    # read is opaque. Each output is a single real derivative.
    wt=np.zeros((n,n))
    graph=[set() for _ in range(n)]
    for r,t in combinations(range(n),2):
        w=-read([r,t,r])/2
        assert w>=-1.e-11
        if w>1.e-12:
            wt[r,t]=wt[t,r]=sqrt(w)
            graph[r].add(t);graph[t].add(r)
    ans=np.zeros((n,n),complex)
    tree=[set() for _ in range(n)]
    unseen=set(range(n))
    classes=[]
    def derivative(p):
        return read(p)/(2*prod(wt[v,u] for u,v in edges(p) if u!=v))
    while unseen:
        root=min(unseen);queue=[root];unseen.remove(root)
        for u in queue:
            for v in sorted(graph[u]&unseen):
                tree[u].add(v);tree[v].add(u)
                ans[v,u]=wt[v,u];ans[u,v]=-wt[v,u]
                queue.append(v);unseen.remove(v)
        classes.append(queue)
        def gap2(i,j):
            if i==j:return 0
            p=path(tree,i,{j})
            return (-1)**len(p)*derivative(p+[j,j]+p[-2::-1])
        dist={v:gap2(root,v) for v in queue}
        base=max(queue,key=lambda v:dist[v])
        if dist[base]>1.e-12:
            for v in queue:
                ans[v,v]=1j*(dist[base]+dist[v]-gap2(base,v))/(2*sqrt(dist[base]))
        chords=[(i,j) for i,j in combinations(sorted(queue),2) if j in graph[i] and j not in tree[i]]
        cycles=[path(tree,j,{i}) for i,j in chords] # close by i->j
        x=np.array([derivative(c+[c[0]]) for c in cycles])
        if not cycles:continue
        if base!=root and dist[base]>1.e-12:
            ys=[]
            for c in cycles:
                # Insert one hold along a nonzero diagonal gap.
                if max(abs(ans[v,v]-ans[c[0],c[0]]) for v in c)>1.e-9:
                    j=max(range(1,len(c)),key=lambda j:abs(ans[c[j],c[j]]-ans[c[0],c[0]]))
                    p=c[:j+1]+c[j:]+[c[0]]
                    dw=(ans[c[j],c[j]]-ans[c[0],c[0]]).imag
                    ys.append(-derivative(p)/dw)
                else:
                    q=min((path(tree,w,set(c))[::-1] for w in queue if abs(ans[w,w]-ans[c[0],c[0]])>1.e-9),key=len)
                    v=q[0]
                    c=rotated(c,next(t for t in c if t!=v))
                    j=c.index(v)
                    p=c[:j]+q+q[::-1]+c[j+1:]+[c[0]]
                    dw=(ans[q[-1],q[-1]]-ans[c[0],c[0]]).imag
                    ys.append((-1)**len(q)*derivative(p)/dw)
            y=np.array(ys)
        else:
            # Any two distinct tree fundamental cycles differ in vertex sets.
            # Anchor on a vertex of one absent from the other, then detour.
            def product_real(c,d):
                if not set(c)-set(d):c,d=d,c
                r=min(set(c)-set(d))
                c=rotated(c,r)
                q=min((path(tree,w,set(d)) for w in c),key=len)
                if len(q)>1 and q[0]==r:
                    r=min(set(c)-{q[0]})
                    c=rotated(c,r)
                j=c.index(q[0])
                d=rotated(d,q[-1])
                p=c[:j]+q+d[1:]+q[::-1]+c[j+1:]+[c[0]]
                return (-1)**(len(q)-1)*derivative(p)
            y=np.zeros_like(x)
            ref=np.argmin(abs(x))
            if 1-x[ref]**2>1.e-10:
                y[ref]=sqrt(1-x[ref]**2)
                for j in range(len(x)):
                    if j!=ref:
                        p=product_real(cycles[j],cycles[ref])
                        y[j]=(x[j]*x[ref]-p)/y[ref]
        for (i,j),c,re,im in zip(chords,cycles,x,y):
            sign=prod(np.sign(ans[v,u].real) for u,v in edges(c))
            ans[j,i]=wt[j,i]*(re+1j*im)*sign
            ans[i,j]=-ans[j,i].conjugate()
    return ans,classes,tree

def compare(K,R,parts,tree):
    # Use the hidden matrix only after inversion, to check the stated orbit.
    errors=[]
    for part in parts:
        idx=np.ix_(part,part)
        options=[]
        for H in [K,K.conj()]:
            a=np.ones(len(K),complex)
            for u in part:
                for v in tree[u]:
                    if part.index(v)>part.index(u):a[v]=a[u]*H[v,u]/abs(H[v,u])
            M=a.conjugate()[:,None]*H*a[None,:]-np.eye(len(H))*H[part[0],part[0]]
            options.append(np.max(abs((M-R)[idx])))
        errors.append(min(options))
    return max(errors)

def examples():
    def make(n,es,diag):
        K=1j*np.diag(np.array(diag,dtype=float))
        for i,j,z in es:
            K[j,i]=z;K[i,j]=-np.conjugate(z)
        return K
    tri=[(0,1,1),(1,2,1j),(2,0,1)]
    other=[(3,4,1),(4,5,1j),(5,3,1)]
    yield 'separate cycles',make(6,tri+other,[0]*6)
    yield 'bridge between cycles',make(6,tri+other+[(2,3,1)],[0]*6)
    yield 'external diagonal',make(5,tri+[(2,3,1),(3,4,1)],[0,0,0,0,1])
    yield 'two touching cycles',make(5,tri+[(2,3,1),(3,4,1j),(4,2,1)],[0]*5)
    yield 'flat band',make(4,[(0,1,1),(1,2,1),(2,3,1),(3,0,1)],[0]*4)
    rng=np.random.default_rng(588)
    for n in range(2,11):
        for k in range(20):
            d=[1]*n if k%2==0 else rng.integers(-1,3,n)
            es=[(i,j,(1+rng.integers(1,4))/3*np.exp(1j*rng.integers(16)*np.pi/8))
                for i,j in combinations(range(n),2) if rng.random()<.2+.25*(k%4)]
            yield 'random',make(n,es,d)

def main():
    calls=0;orders=[];total=0
    for name,K in examples():
        oracle=Oracle(K)
        R,parts,tree=recover(len(K),oracle)
        assert compare(K,R,parts,tree)<1.e-8,name
        assert oracle.max_order<=4*len(K)+2
        if name!='random':print(name,'components',len(parts),'calls',oracle.calls,'order',oracle.max_order)
        calls+=oracle.calls;orders.append(oracle.max_order);total+=1
    print('Recovered',total,'models of sizes 2 to 10 with maximum entry error below 1e-8 after allowed transformations')
    print('derivative calls',calls,'highest order',max(orders))
    print('Input consists of ideal mixed derivatives, not finite-difference estimates.')
if __name__=='__main__':main()
