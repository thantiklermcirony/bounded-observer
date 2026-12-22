"""Put the same modulation on the primordial spectrum in the earlier sky model."""
from waves import *
from detail import rays,mesh,grid0,grid1,lo,maxl,binall,m,Err,frequencies
from sources import build
from pathlib import Path
import sys
cycles=[1,2,4,8,16,32]
def primary(bs,src,grid,stride,stop=37):
    dist=mesh(*grid)[1]
    q=CubicSpline(bs,src,axis=0)
    ns=np.arange(int(15/np.sqrt(W))+stride//2,int(stop/np.sqrt(W)),stride,dtype=np.int64)
    b=frequencies(ns)
    mods=np.stack([patch(b,f) for f in cycles])
    out=[]
    for i in range(0,len(ns),64):
        n=ns[i:i+64]
        t=b[i:i+64]
        tf=rays(n,W,dist,q(t),lo,maxl)[:,0]
        T,E=tf[:,:,0],tf[:,:,1]
        ell=binall(np.stack([T*T,T*E,E*E],axis=1)*m)
        v=2*(2.72548e6)**2*AS*(t/(.05*RD))**(NS-1)*stride/(n+1)
        out.append(ell*v[:,None,None])
    response=np.concatenate(out)
    return np.einsum('ij,jkl->ikl',mods,response)/Err
def solvegrid(grid,n,tol,filename,strides):
    if len(sys.argv)==2:
        file=np.load(Path(sys.argv[1])/filename)
        b=file['bs']
        s=file['src'][:,:,-1:,:]
    else:
        b=np.linspace(.4,40.,397)
        s=build(b,[1.e6],n,tol,grid)
    return [primary(b,s,grid,j) for j in strides]
def main():
    a,b=solvegrid(grid0,28,2.e-7,'fltrans.npz',[32,16])
    c=solvegrid(grid1,32,1.e-7,'flcheck.npz',[12])[0]
    print('m max_TT max_TE max_EE l2_189 stride_change coarse_to_fine')
    for i,k in enumerate(cycles):
        print(k,*('%.6g'%v for v in [*abs(c[i]).max(axis=1),np.linalg.norm(c[i]),
               abs(a[i]-b[i]).max(),abs(b[i]-c[i]).max()]))
if __name__=='__main__':main()
