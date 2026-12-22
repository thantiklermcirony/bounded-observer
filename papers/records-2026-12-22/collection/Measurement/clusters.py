"""Independent real-spin Wolff measurement at zero chemical potential."""
from numba import njit
import numpy as np, math,json,sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

@njit(nogil=True)
def clusters(M,T,F,seed,warm,blocks,perblock,lags,hot):
    np.random.seed(seed)
    V=M*T
    S=np.zeros((V,4))
    adj=np.empty((V,4),np.int32)
    for i in range(V):
        S[i,0]=1.
        if hot:
            norm=0.
            for j in range(4):
                v=np.random.randn()
                S[i,j]=v
                norm+=v*v
            for j in range(4):S[i,j]/=math.sqrt(norm)
        x=i%M
        adj[i,0]=i+1 if x!=M-1 else i+1-M
        adj[i,1]=i-1 if x!=0 else i-1+M
        adj[i,2]=(i+M)%V
        adj[i,3]=(i+V-M)%V
    out=np.zeros((blocks,len(lags)+1))
    line=np.zeros(T)
    mark=np.zeros(V,np.int32)
    todo=np.empty(V,np.int32)
    proj=np.empty(V,np.float64)
    for step in range(1,1+warm+perblock*blocks):
        a,b,c,d=np.random.randn(),np.random.randn(),np.random.randn(),np.random.randn()
        norm=math.sqrt(a*a+b*b+c*c+d*d)
        a/=norm
        b/=norm
        c/=norm
        d/=norm
        start=np.random.randint(V)
        todo[0]=start
        mark[start]=step
        proj[start]=a*S[start,0]+b*S[start,1]+c*S[start,2]+d*S[start,3]
        n=1
        p=0
        while p<n:
            i=todo[p]
            z=proj[i]
            line[i//M]+=abs(z)
            S[i,0]-=2*z*a
            S[i,1]-=2*z*b
            S[i,2]-=2*z*c
            S[i,3]-=2*z*d
            p+=1
            for dr in range(4):
                j=adj[i,dr]
                if mark[j]==step:continue
                u=a*S[j,0]+b*S[j,1]+c*S[j,2]+d*S[j,3]
                if z*u>0 and np.random.random()<1-math.exp(-2*F*z*u):
                    mark[j]=step
                    todo[n]=j
                    proj[j]=u
                    n+=1
        if step>warm:
            block=(step-warm-1)//perblock
            out[block,0]+=n
            for k in range(len(lags)):
                sep=lags[k]
                if sep>=n:continue
                val=0.
                for t in range(T):
                    nt=t+sep
                    if nt>=T:nt-=T
                    val+=line[t]*line[nt]
                out[block,k+1]+=4*val/n
        line.fill(0.)
    assert np.max(np.abs((S*S).sum(1)-1))<1.e-9
    return out/perblock

def plan():
    for k,(F,xi,M,warm,blocks,perblock,r) in enumerate([
        (2.,7.89,32,24000,12,50000,8),
        (2.2,13.95,56,28000,12,40000,8),
        (2.4,25.7,103,40000,12,20000,8),
        (2.6,47.07,188,52000,12,10000,8)]):
        for j in range(r):
            yield M,M*4,F,xi,710003+17*k+j,warm,blocks,perblock,j%2
def measure(p):
    M,T,F,xi,seed,warm,blocks,perblock,hot=p
    lags=[0]+[round(xi*k/2) for k in range(1,7)]
    results=clusters(M,T,F,seed,warm,blocks,perblock,np.array(lags),hot)
    return [p,lags,results.tolist()]
def main():
    clusters(3,6,1.,8,10,2,5,np.array([0,1,2]),0)
    with Path(sys.argv[1]).open("x",encoding="ascii",newline="\n") as f,ThreadPoolExecutor(6) as pool:
        for row in pool.map(measure,plan()):
            print(json.dumps(row,separators=(',',':')),file=f,flush=True)
            print(row[0],flush=True)
if __name__=='__main__':main()
