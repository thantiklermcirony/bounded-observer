"""All-band response for a deliberately re-fitted counterexample."""
from detail import *
def wider(bs,src,grid=grid0,stride=64):
    S=CubicSpline(bs,src,axis=0)
    dist=mesh(*grid)[1]
    ns=np.arange(ceil(bs[0]/sqrt(W))+stride//2-1,int(bs[-1]/sqrt(W)),stride,dtype=np.int64)
    result=[]
    for j in range(0,len(ns),24):
        n=ns[j:j+24]
        b=frequencies(n)
        tf=rays(n,W,dist,S(b),lo,maxl)
        T,E=tf[...,0],tf[...,1]
        def pair(x,y):return binall(m*x[:,:,None,:]*y[:,None,:,:])
        v=2*(2.72548e6)**2*AS*(b/(.05*RD))**(NS-1)*stride/(n+1)
        mat=np.stack([pair(T,T),.5*(pair(T,E)+pair(E,T)),pair(E,E)],axis=3)
        result.append(mat*v[:,None,None,None,None])
    return ns,np.concatenate(result)
