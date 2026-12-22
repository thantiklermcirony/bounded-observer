"""Conditional velocity-geometry analysis of LHCb teaching sample."""
from pathlib import Path
import sys,hashlib
from four import solve,report,idx
import numpy as np
import io,uproot
class Partial(io.RawIOBase):
    def __init__(self,folder):
        self.pos=0;self.total=444723234
        self.blobs=[(421219332,(folder/"meta").read_bytes()),(0,(folder/'start').read_bytes()),(444198946,(folder/'end').read_bytes())]
    def tell(self):return self.pos
    def seek(self,offset,whence=0):
        self.pos=offset+[0,self.pos,self.total][whence]
        return self.pos
    def read(self,n=-1):
        p=self.pos
        if n<0:n=self.total-p
        for start,data in self.blobs:
            if p>=start and p+n<=start+len(data):
                self.pos+=n
                return data[p-start:p-start+n]
        raise ValueError((p,n))

def verify(folder):
    for line in Path(__file__).with_name('inputs.txt').read_text().splitlines():
        h,f=line.split('  ')
        if f in ['start','end','meta']:assert hashlib.sha256((folder/f).read_bytes()).hexdigest()==h
def velocity(mom,m):
    e=np.sqrt(m**2+np.sum(mom*mom,axis=-1,keepdims=True))
    tracks=np.concatenate((e,mom),axis=-1)
    net=tracks.sum(axis=1)
    mass=np.sqrt(net[:,0:1]**2-np.sum(net[:,1:]**2,axis=1,keepdims=True))
    U=np.concatenate(((net/mass)[:,None,:],tracks/m),axis=1)
    return U,mass[:,0]
def pair(U):
    C=(U*np.array([1,-1,-1,-1]))@U.transpose(0,2,1)
    assert abs(C.diagonal(axis1=1,axis2=2)-1).max()<1e-6
    C[:,range(4),range(4)]=1
    return np.arccosh(np.maximum(1,C))
def run(folder):
    verify(folder)
    with uproot.open(Partial(folder)) as root:
        tree=root['DecayTree']
        print('entries in source',tree.num_entries)
        data=np.stack([tree[f'H{i}_P{ax}'].array(entry_stop=3000,library='np') for i in range(1,4) for ax in 'XYZ'],axis=-1)
        P=data.reshape(3000,3,3)
    assert np.all(np.isfinite(P))
    for m in [493.677,139.57039]:
        U,ms=velocity(P,m)
        D=pair(U)
        v=U[:,:,1:]/U[:,:,0:1]
        diff=v[:,:,None,:]-v[:,None,:,:]
        flat=np.linalg.norm(diff,axis=3)
        assert max(solve(flat))==0
        er,t,c=solve(D,detail=True)
        report('Common mass %.5f'%m,er)
        print('ordinary three-velocity Euclidean controls',len(flat),'nonflat 0')
        # invariance under a common x boost at 0.6 in units with c=1
        L=np.eye(4);L[:2,:2]=[[1.25,-.75],[-.75,1.25]]
        d2=pair(U@L.T)
        e2=solve(d2)
        assert abs(e2-er).max()<1e-6
        print('invariance check passed at 1e-6')
        print('first event, six distances',' '.join('%.8f'%d for d in D[0][idx]))
        print('witness',' '.join('%.8f'%d for d in c[0]),'error %.8f'%er[0])
        print('fitted',' '.join('%.8f'%d for d in t[0][idx]))
        # Independent lower bound from momentum conservation.
        r=D[:,0,1:]
        w=np.sinh(r)/r
        w=w/w.sum(axis=1,keepdims=True)
        sq=((D[:,1:,1:]**2)@w[:,:,None])[:,:,0]
        u=np.sqrt(.5*(w*sq).sum(axis=1)/(w*r**2).sum(axis=1))
        lower=(u-1)/(u+1)
        assert lower.min()>-1e-7 and (er-lower).min()>-1e-6
        print('momentum lower bound positive count',sum(lower>1e-7),'median percent %.6f'%np.median(lower*100))
if __name__=='__main__':run(Path(sys.argv[1]))
