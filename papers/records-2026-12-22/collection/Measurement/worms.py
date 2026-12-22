"""Positive directed-link expansion of an O(4) spin lattice."""
import math, numpy as np
from numba import njit
@njit(nogil=True)
def shuffle_loops(links,prev,adj,h,T):
    # Assign a separate identity to each directed occurrence.
    n=len(prev)
    count=prev.sum()
    arc=np.empty(count,np.int32)
    dest=np.empty(count,np.int32)
    ptr=np.zeros((n,2),np.int32)
    p=0
    for i in range(n):
        for s in range(2):
            base=p
            for d in range(4):
                for k in range(links[i,s,d]):
                    arc[p]=8*i+d
                    dest[p]=2*adj[i,d]+s
                    p+=1
            assert p==base+prev[i,s]
            ptr[i,s]=base
    # Random permutation of the outgoing identities in each (vertex,color).
    perm=np.arange(count,dtype=np.int32)
    for i in range(n):
        for s in range(2):
            j=ptr[i,s]
            for k in range(prev[i,s]-1,0,-1):
                q=j+np.random.randint(0,k+1)
                perm[j+k],perm[q]=perm[q],perm[j+k]
    nxt=np.empty(count,np.int32)
    for k in range(count):
        i=dest[k]//2
        s=dest[k]%2
        nxt[k]=perm[ptr[i,s]]
        ptr[i,s]+=1
    links.fill(0)
    prev.fill(0)
    flux=0
    for k in range(count):
        if nxt[k]<0:continue
        disp=0
        j=k
        while True:
            d=arc[j]&3
            disp+=(d==2)-(d==3)
            j=nxt[j]
            if j==k:break
        assert disp%T==0
        a=h*disp
        u=math.exp(-abs(a))
        # Probability proportional to exp(a), exp(-a), 1 and 1.
        r=np.random.random()*(1+u)*(1+u)
        if r<1:
            s=0
            flip=a<0
        elif r<1+u*u:
            s=0
            flip=a>=0
        else:
            s=1
            flip=np.random.random()<.5
        if s==0:flux+=(-disp if flip else disp)
        j=k
        while True:
            d=arc[j]&3
            i=arc[j]//8
            if flip:
                i=adj[i,d]
                d=d^1
            links[i,s,d]+=1
            prev[adj[i,d],s]+=1
            old=j
            j=nxt[j]
            nxt[old]=-1
            if j==k:break
    return flux

@njit(nogil=True)
def run(M,T,F,h,seed,warm,samples,initial=0,period=256):
    np.random.seed(seed)
    n=M*T
    links=np.zeros((n,2,4),np.int32)
    prev=np.zeros((n,2),np.int32)
    adj=np.empty((n,4),np.int32)
    weights=np.zeros((2,4),np.float64)
    for i in range(n):
        x=i%M
        adj[i,0]=i+1 if x!=M-1 else i+1-M
        adj[i,1]=i-1 if x!=0 else i-1+M
        adj[i,2]=(i+M)%n
        adj[i,3]=(i+n-M)%n
    for s in range(2):
        for d in range(4):
            weights[s,d]=math.exp(h*((d==2)-(d==3))*(1-s))
    flux=0
    if initial==1:
        for i in range(n):
            if i%M%3==0:
                links[i,0,2]=1
                prev[i,0]=1
                flux+=1
            if (i//M)%3==1:
                links[i,1,0]=1
                prev[i,1]=1
    records=np.empty(samples,np.int32)
    cost=0
    for step in range(samples+warm):
        x=np.random.randint(0,n)
        origin=x
        s=np.random.randint(0,2)
        while True:
            cost+=1
            r=np.random.randint(0,8)
            d=r&3
            y=adj[x,d]
            w=weights[s,d]
            if r<4:
                ratio=F*.5*w*(prev[y,s]+1)/((links[x,s,d]+1)*(prev[y,0]+prev[y,1]+2))
                if np.random.random()<ratio:
                    links[x,s,d]+=1
                    prev[y,s]+=1
                    if s==0:flux+=(d==2)-(d==3)
                    x=y
            elif links[y,s,d^1]>0:
                ratio=2*w*links[y,s,d^1]*(prev[x,0]+prev[x,1]+1)/(F*prev[x,s])
                if np.random.random()<ratio:
                    links[y,s,d^1]-=1
                    prev[x,s]-=1
                    if s==0:flux+=(d==2)-(d==3)
                    x=y
            if x==origin:break
        if period>0 and (step+1)%period==0:
            flux=shuffle_loops(links,prev,adj,h,T)
        if step>=warm:
            assert flux%T==0
            records[step-warm]=flux//T
    for i in range(n):
        for s in range(2):
            a=0
            b=0
            for d in range(4):
                a+=links[i,s,d]
                b+=links[adj[i,d],s,d^1]
            assert a==b and a==prev[i,s]
    assert flux==links[:,0,2].sum()-links[:,0,3].sum()
    return records,cost
