"""Independent sparse Hamiltonian with separate head color and memory.
Build actual local matrices rather than evaluating a product of probabilities.
All reported physical times use J=hbar=1. Energy shift contributes a global phase.
"""
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import expm_multiply
from math import comb

def expand(v):
    # v is an odd positive unit vector. At depth d the residual for each
    # side is parked at +/-d. At d=1 there is one input column.
    r=len(v)//2
    ans=[]
    for d in range(1,r+1):
        a={}
        if d==1:
            a[0]=[(-1,np.linalg.norm(v[:r])),(0,v[r]),(1,np.linalg.norm(v[r+1:]))]
        else:
            for y in range(1-d,d):
                if abs(y)<d-1:
                    a[y]=[(y,1.)]
                else:
                    z=-d if y<0 else d
                    tail=np.linalg.norm(v[:r-d+1] if y<0 else v[r+d:])
                    first=v[r+y]
                    angle=np.hypot(first,tail)
                    a[y]=[(y,first/angle),(z,tail/angle)]
        ans.append(a)
    return ans
def undo(steps,r):
    # Adjacent rotations on the full line. Unused components continue as failures.
    ans=[]
    for d in range(r,0,-1):
        a=steps[d-1];u={}
        if d==1:
            first=np.array([b for _,b in a[0]])
            orth=np.array([-first[1],first[0],0.])
            orth/=np.linalg.norm(orth)
            rows=[orth,first,np.cross(first,orth)]
            for j in range(3):
                u[j-1]=[(i-1,row[j]) for i,row in enumerate(rows)]
        else:
            for y in [1-d,d-1]:
                (_,a0),(z,b0)=a[y]
                u[y]=[(y,a0),(z,-b0)]
                u[z]=[(y,b0),(z,a0)]
        ans.append(u)
    return ans

def example(n,r,M,kind,common):
    assert n%2==0 and r>=1
    L=2*r+n+1
    W=2*r+1
    v=np.sin(np.pi*np.arange(1,W+1)/(W+1));v/=np.linalg.norm(v)
    lead=expand(v);rear=undo(lead,r)
    phase=lambda y:np.exp(1j*(.61*y+.42*y*y))
    # Four-state physical sites (empty or head with blank,0,1), plus a memory qutrit.
    # In the single head sector use 9 components per position.
    def coord(j,z,y):
        if j<r:return 0,y,j-r
        if z:return 2*(j-r)-z,y,z
        if j<=n+r:return 2*(j-r),y,0
        return 2*n,y,n+r-j
    seen={coord(0,0,0)}
    old={(0,0):0}
    tot=1;degrees=[0]
    row=[];col=[];data=[]
    g=np.ones(M);g[0]=4/25;g[1]=2/5
    if kind=='cycle':
        g=np.sqrt(np.arange(1,M+1)*np.arange(M,0,-1))/((M+1)/2)
    for j in range(M):
        nextpos={}
        X=[];Y=[];V=[]
        for (z,y),a in old.items():
            if z:
                terms=[(z+1,y,1.)]
            elif j<r:
                terms=[(0,h,u) for h,u in lead[j][y]]
            elif j<r+n:
                h=y+(-1 if (j-r)%2 else 1)
                terms=[(0,y,.5),(0,h,.5),(1,y,.5),(1,h,-.5)]
            elif j<r+n+r:
                terms=[(0,h,u) for h,u in rear[j-r-n].get(y,[(y,1.)])]
            else:
                terms=[(0,y,1.)]
            for z2,h,u in terms:
                k=(z2,h)
                if k not in nextpos:
                    xyz=coord(j+1,z2,h)
                    assert xyz not in seen
                    seen.add(xyz)
                    nextpos[k]=tot;tot+=1;degrees.append(0)
                b=nextpos[k]
                deltas=[abs(s-t) for s,t in zip(coord(j,z,y),coord(j+1,z2,h))]
                assert max(deltas)<=2 and 1<=sum(deltas)<=3
                if common or r<=j<r+n:
                    u*=phase(h)*phase(y).conjugate()
                X.append(b);Y.append(a);V.append(u)
                degrees[b]+=1;degrees[a]+=1
                # One port swaps the label with the stationary memory, on one edge.
                swap=j==L-1 and z==0 and y==0
                for s in range(9):
                    head,memory=divmod(s,3)
                    q=3*memory+head if swap else s
                    row.append(9*b+q);col.append(9*a+s);data.append(g[j]*u)
        small=coo_matrix((V,(np.array(X)-min(X),np.array(Y)-min(Y)))).tocsr()
        assert np.max(abs((small.getH()@small).toarray()-np.eye(len(old))))<1e-12
        old=nextpos
    assert max(degrees)<=8
    H=coo_matrix((data,(row,col)),shape=(tot*9,tot*9),dtype=complex).tocsr()
    H=H+H.getH()
    # Two columns with external labels 0,1 form a maximally entangled state.
    ini=np.zeros((tot*9,2),dtype=complex)
    ini[3,0]=ini[6,1]=1/np.sqrt(2)
    times=25
    final=2*L if kind=='fast' else np.pi*(M+1)/2
    xx=expm_multiply(-1j*H,ini,start=0,stop=final,num=times,traceA=0)
    a=np.zeros(M+1);a[0]=1
    J=diags([g,g],[-1,1],shape=(M+1,M+1),format='csr')
    traj=expm_multiply(-1j*J,a,start=0,stop=final,num=times,traceA=0)
    clock=np.sum(abs(traj[:,L:])**2,axis=1)
    # Independent combinatorial prediction.
    ph=np.array([phase(j) for j in range(-r,r+1)])
    if common:ph=np.ones_like(ph)
    P=np.array([[comb(n,n//2+i-j)/2**n if abs(i-j)<=n//2 else 0
                 for i in range(W)] for j in range(W)])
    accept=abs(np.vdot(v*ph,P@(v*ph)))**2
    for k,y in enumerate(xx):
        assert abs(np.linalg.norm(y)-1)<1e-11
        y=y.reshape(tot*3,3,2)
        delivered=np.sum(abs(y[:,1:])**2)
        bell=np.sum(abs(y[:,1,0]+y[:,2,1])**2)/2
        assert abs(delivered-clock[k]*accept)<2e-11
        assert abs(bell-delivered)<2e-11
        if kind=='cycle':
            q=np.sin(np.pi*k/(times-1))**2
            tail=sum(comb(M,i)*q**i*(1-q)**(M-i) for i in range(L,M+1))
            assert abs(clock[k]-tail)<1e-10
    if kind=='cycle':assert abs(abs(np.vdot(xx[-1],ini))-1)<1e-11
    print(f"{kind:6s} {n} {W} {M:3d} {tot:4d} {tot*9:6d} {max(degrees)} {common!s:5s} {accept:.8f} {max(clock)*accept:.8f}")

if __name__=='__main__':
    print("clock  n W   M  pos    dim deg share   port     best sampled Bell weight")
    for n,r in [(2,1),(4,2),(6,3)]:
        L=n+2*r+1
        for mode in ['fast','cycle']:
            for shared in [True,False]:
                example(n,r,(4 if mode=='fast' else 2)*L,mode,shared)
    print("300 single-time comparisons of full output, reference overlap and clock prediction passed.")
