"""R591. Reversible transport, finite Fourier tests and stress ranks."""
from itertools import combinations,combinations_with_replacement,product
from math import gcd,pi
import numpy as np

old=np.array([[1,0,-3,-3],[2,-1,0,2],[3,-3,-1,-1],[2,3,-3,2],[2,-2,-1,3],
 [3,0,-1,-3],[1,0,3,2],[2,3,-1,0],[1,-2,3,-3],[2,1,-2,2]],dtype=np.int64)
near=np.array([[-1,2,0,0],[-1,2,-2,-2],[1,0,2,0],[-1,2,2,-2],[-1,0,0,2],
 [0,0,0,1],[1,2,2,2],[1,2,-2,-2],[-1,0,2,0],[0,1,-1,1]],dtype=np.int64)
two=np.array([[-2,3,6,0],[2,3,0,-6],[2,6,3,0],[2,6,0,-3],[-2,0,6,-3],
 [2,0,3,-6],[-2,6,0,-3],[-2,6,3,0],[2,6,0,3],[2,3,-6,0]],dtype=np.int64)
g=np.diag([1,-1,-1,-1]).astype(np.int64)
pairs=list(combinations(range(4),2))
sym=list(combinations_with_replacement(range(4),2))
rc=[p for p in combinations_with_replacement(range(6),2) if p!=(2,3)]

def rank(mat):
    p=1009
    assert all(p%j for j in range(2,32))
    M=np.array(mat,dtype=np.int64)%p
    if len(M)==0:return 0
    i=0
    for j in range(M.shape[1]):
        rows=np.flatnonzero(M[i:,j])
        if not rows.size:continue
        k=i+rows[0];M[[i,k]]=M[[k,i]]
        M[i]=M[i]*pow(int(M[i,j]),-1,p)%p
        M[i+1:]=(M[i+1:]-M[i+1:,j:j+1]*M[i])%p
        i+=1
        if i==len(M):break
    return i

def wedge(a,b):
    return np.array([a[i]*b[j]-a[j]*b[i] for i,j in pairs])
def symbol(d,v):
    x=wedge(d,g@v)
    r=np.array([x[i]*x[j] for i,j in rc])
    assert x[0]*x[5]-x[1]*x[4]+x[2]*x[3]==0
    z=[]
    for i,j in sym[1:]:
        y=np.zeros((4,4),dtype=np.int64)
        y[i,j]=y[j,i]=1
        if i==j:y[0,0]=1
        z.append(wedge(d,y@g@d))
    return np.kron(np.array(z).T,r)

def stream(d,v):
    assert v@g@v>0 and v@d==0
    return (4*np.outer(g@v,g@v)-(v@g@v)*g).flatten()

def menus(q,D):
    r=np.array(list(product(range(1-q,q),repeat=3)),dtype=np.int64)
    n=(r*r).sum(axis=1)
    r=r[np.isin(n,[5,8]) if q==3 else n<q*q]
    rows=[];cal=[];vectors=[]
    for d in D:
        assert d@g@d<0
        basis=[];vset=[]
        for z in r[r@d[1:]==-d[0]*q]:
            v=np.r_[q,z].astype(np.int64)
            if q==3 and z@z==8:v*=2
            if q==3:assert v@g@v==4
            x=stream(d,v)
            if rank(basis+[x])==len(basis)+1:
                basis.append(x);vset.append(v)
                rows.append(symbol(d,v))
                if len(basis)==6:break
        assert len(vset)==6
        vectors.append(vset)
        cal.append(np.linalg.svd(np.array(basis)/np.array(vset)[:,0,None]**2/4,
                                 compute_uv=False)[-1])
    assert rank(np.vstack(rows))==170
    print('Tick',q,'ten independent sets of six, derivative rank mod 1009 = 170')
    print('  least singular value, unit energy, full trace-free arrays %.7f'%min(cal))
    return np.array(vectors)

def disjoint(q,D,M):
    waves=np.array([k*np.r_[q*d[0],d[1:]] for d in D for k in (1,2,4)])
    count=0
    for j,u in enumerate(waves):
        hits=np.any(np.all((waves[None,:,:]-np.arange(1,M,2)[:,None,None]*u)%M==0,axis=-1),axis=0)
        assert hits[j]
        count+=int(hits.sum()-1)+int((2*u%M==0).all())
    return count

def fourier(V,M):
    # All sites, all lanes and all ticks, keeping only one slice in memory.
    q=3
    ij=tuple(np.array(sym).T)
    x=np.indices((M,M,M),dtype=np.int64).reshape(3,-1)
    packets=[];tensors=[];shifts=[];pred=[];modes=[]
    for d,A in zip(two,V):
        for i,k in enumerate([1,2,4]):
            modes.append(k*np.r_[q*d[0],d[1:]])
            period=M//gcd(M,*modes[-1])
            alpha=pi/period
            c=np.exp(1j*alpha)/(period*np.sin(alpha))
            coeff=np.zeros(10,dtype=complex)
            for j in range(2):
                v=A[2*i+j];r=v[1:]*q//v[0]
                assert np.array_equal(r*v[0],q*v[1:])
                shifts.append(tuple(r))
                pos=(k*(d[1:]@x)-j*(M//4))%M
                bit=(pos<M//4)|(pos>=3*M//4)
                assert bit.sum()==M**3//2
                packets.append(bit.reshape((M,M,M)))
                t=q*np.outer(v,v)//v[0]
                assert np.array_equal(t*v[0],q*np.outer(v,v))
                assert not (d@t).any()
                tensors.append(t[ij])
                coeff+=(-1j)**j*c*t[ij]
            pred.append(coeff)
    A=np.array(packets,dtype=np.int16);first=A.copy()
    T=np.array(tensors,dtype=np.int16)
    assert abs(T).max()*len(T)<2**15
    modes=np.array(modes)
    found=np.zeros_like(pred,dtype=complex)
    roots=np.exp(-2j*pi*np.arange(M)/M)
    ix=tuple((modes[:,1:]%M).T)
    assert not np.any(np.all(modes[:,1:]%M==0,axis=1))
    for s in range(M):
        X=T.T@A.reshape(len(A),-1)
        assert np.array_equal(X.sum(axis=1)*2,T.sum(axis=0)*M**3)
        X=X.reshape(10,M,M,M)
        Y=np.fft.fftn(X,axes=(1,2,3))[(slice(None),)+ix].T
        found+=roots[s*modes[:,0]%M,None]*Y/M**4
        for j,dr in enumerate(shifts):
            A[j]=np.roll(A[j],dr,axis=(0,1,2))
    assert np.array_equal(first,A)
    assert abs(found-np.array(pred)).max()<2e-11
    print('  %d sites x %d ticks, 60 lanes, 30 complex modes x 10 stress entries'%(M**3,M))
    print('  Fourier errors below 2e-11, arrays scaled by 3, all charge and return checks passed')
    i=next(i for i,r in enumerate(shifts) if any(a%2 for a in r) and first[i,0,0,0])
    loc=np.zeros(3,dtype=int);z=np.array(shifts[i])
    a=np.zeros(3,dtype=int);b=(M//2*z)%M
    perm=[0,1,2];visits=[]
    for s in range(M):
        if np.array_equal(loc,a):perm[1],perm[0]=perm[0],perm[1];visits.append(s)
        if np.array_equal(loc,b):perm[1],perm[2]=perm[2],perm[1];visits.append(s)
        loc=(loc+z)%M
    assert visits==[0,M//2] and perm==[1,2,0] and not loc.any()
    print('  Tagged transfer by two local swaps, stationary receiver at tick',M//2)

def thinning(V,M,L):
    assert M%L==0 and (M//L)%32==0
    K=M//L
    waves=np.array([k*np.r_[3*d[0],d[1:]] for d in two for k in (1,2,4)])
    for j,u in enumerate(waves):
        d=two[j//3]
        axis=next(i for i in range(1,4) if d[i]==0)
        for v in V[j//3,2*(j%3):2*(j%3)+2]:
            r=v[1:]*3//v[0]
            e=np.eye(4,dtype=int)[axis]
            e[0]=-r[axis-1]
            assert e@np.r_[1,r]==0
            for z in range(L):
                counts=np.sum(np.all((waves[None,:,:]-np.arange(1,M,2)[:,None,None]*u-z*K*e)%M==0,axis=-1),axis=0)
                assert counts[j]==(gcd(M,*u) if z==0 else 0)
                assert counts.sum()==counts[j]
    print('  Sparse transport, M',M,'dilution',L,'all unwanted target-mode hits excluded')

def main():
    for q,D in [(18,old),(2,near),(3,two)]:
        V=menus(q,D)
        assert not disjoint(q,D,32)
        print('  Fourier conflicts at M=16 and M=32:',disjoint(q,D,16),disjoint(q,D,32))
    fourier(V,32)
    thinning(V,128,4)
    thinning(V,512,16)
    for M in (32,64,128,256):
        k=4
        c=k/(M*np.sin(pi*k/M))
        print('  M',M,'absolute coefficient for the fourth mode %.9f, limit 1/pi'%c)
    print('PASS')
if __name__=='__main__':main()
