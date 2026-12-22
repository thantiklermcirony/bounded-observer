"""Initial constraints, primary line of sight and binned quadratic transfer matrices."""
from pathlib import Path
import sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'Departure'))
from horizon import *
import sources
from certificate import raw,score,h,y,s,u,l
Y=10600.
Wp=3*B*Y+4*G*Y**2
Wc=3*C0*Y
Wn=4*N*Y**2
J=Wp+Wc+Wn
H=sqrt(A/Y**2+C*Y+R*Y**2)
def prepare(b,n,z):
    # Each column has its own constraint-satisfying spatial potential.
    ad,vp,vc,v,ep,ec,q=z
    P=-3*J*(ad+H*v/b)/(2*b*b+3*J)
    dn=-(Wp*ep+Wc*ec)/Wn
    vn=-(Wp*vp+Wc*vc)/Wn
    t=np.zeros(7+3*(n+1))
    t[:5]=P,3*(P+ad+ec),v+vc,3*(P+ad+ep),v+vp
    t[7]=P+ad+ep
    t[8]=(v+vp)/sqrt(3.)
    t[n+8]=P+ad+dn
    t[n+9]=(v+vn)/sqrt(3.)
    t[n+10]=q
    assert abs(check(Y,b,n,t)[4])<1.e-11
    return t
def one(b,z,n=28,tol=2.e-7,grid=grid0):
    # Worker-local override, reverted even if integration fails.
    original=sources.seed
    try:
        sources.seed=lambda start,b,n: prepare(b,n,z)
        return sources.single(b,Y,n,tol,grid)
    finally:
        sources.seed=original
def batch(args):
    b,ids,n,tol,grid=args
    return np.stack([one(b,z,n,tol,grid) for z in np.eye(7)[list(ids)]],axis=1)
def collect(bs,ids=range(7),n=28,tol=2.e-7,grid=grid0,workers=5):
    with ProcessPoolExecutor(max_workers=workers) as pool:
        return np.stack(list(pool.map(batch,[(b,ids,n,tol,grid) for b in bs])))
def frequencies(ns):return np.sqrt(W*ns*(ns+2))
def quad(tf,n,stride):
    # tf shape degree, starting column, angular order, T and E.
    t,e=tf[...,0],tf[...,1]
    v=2*(2.72548e6)**2*AS*(frequencies(n)/(.05*RD))**(NS-1)*stride/(n+1)
    def pair(x,y):
        return binning(mult*(x[:,:,None,:]*y[:,None,:,:]))
    return np.stack([pair(t,t),.5*(pair(t,e)+pair(e,t)),pair(e,e)],axis=3)*v[:,None,None,None,None]
def bands(bs,z,grid=grid0,stride=64):
    S=CubicSpline(bs,z,axis=0)
    dist=mesh(*grid)[1]
    ns=np.arange(ceil(bs[0]/sqrt(W))+stride//2-1,int(bs[-1]/sqrt(W)),stride,dtype=np.int64)
    out=[]
    for i in range(0,len(ns),48):
        n=ns[i:i+48]
        tf=rays(n,W,dist,S(frequencies(n)),lo,hi)
        out.append(quad(tf,n,stride))
    return ns,np.concatenate(out)
def make():
    bs=np.linspace(.4,40.,397)
    src=collect(bs)
    n,p=bands(bs,src)
    return bs,src,n,p
if __name__=='__main__':
    bs,src,n,p=make()
    print('degrees',len(n),'shape',p.shape)
    if len(sys.argv)==2:np.savez(sys.argv[1],bs=bs,src=src,n=n,p=p)
