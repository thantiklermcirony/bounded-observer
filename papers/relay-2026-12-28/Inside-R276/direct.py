"""Independent small full tensors. No propagation of Pauli support in this check."""
import numpy as np
from row import row,power,one,insertions,pauli_power
from chain import kernel
from math import sqrt

def apply(signal,qubits,g):
    w=np.moveaxis(signal,qubits,[0,1])
    return np.moveaxis((g@w.reshape(4,-1)).reshape(w.shape),[0,1],qubits)

def direct(n,t,reps=256):
    phi,R=row(n,t)
    rng=np.random.default_rng(2766+n+t)
    ans=[]
    for _ in range(reps):
        V=np.zeros((2,)*n,complex)
        V[(0,)*n]=1
        def gates(v,b,k):
            # independent QR Haar pairs. Input and radiation legs are spectators.
            for _ in range(b*k):
                i,j=rng.choice(b,2,replace=False)
                z=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4))
                g,r=np.linalg.qr(z)
                g*=r.diagonal()/abs(r.diagonal())
                v=apply(v,[i,j],g)
            return v
        V=gates(V,n,8)
        for j in range(t):
            b=n-j+1
            # Sites: survivors, older radiation, row inputs. Place the new
            # entrant immediately behind survivors. Emit last two live sites.
            V=np.tensordot(V,np.eye(2),axes=0)
            V=np.moveaxis(V,-2,b-1)
            V=gates(V,b,5)
            V=np.moveaxis(V,[b-2,b-1],[b-2+2*j,b-1+2*j])
        U=V.reshape(-1,2**t)@R.conj().T
        assert np.linalg.norm(U.conj().T@U-np.eye(2**t))<2.e-11
        dim=n+t
        U=U.reshape((2,)*(dim+t))
        v=np.zeros(2*t)
        for a in range(t):
            f=np.moveaxis(phi.reshape((2,)*t+(-1,)),a,0).reshape(2,2**(t-1),-1)
            for p in range(2*t):
                ix=[dim+a,n-t+p]+[dim+j for j in range(t) if j!=a]
                x=np.moveaxis(U,ix,range(t+1)).reshape(4,2**(t-1),-1)
                L=np.einsum("kxy,ixw->kiyw",x,f).reshape(8,-1)
                M=(L@L.conj().T).reshape(4,2,4,2)
                M-=np.einsum("ab,ij->aibj",np.eye(4)/4,np.einsum("aiaj->ij",M))
                M-=np.einsum("ij,ab->aibj",np.eye(2)/2,np.einsum("aibi->ab",M))
                v[p]+=2*np.linalg.norm(M)**2/(15*t)
        ans.append(v)
    data=np.array(ans)
    a=power(n,t)
    exact=np.array([one(n,t,a,e,pick=k) for e in range(1,t+1) for k in ("old","fresh")])
    avg=data.mean(axis=0)
    se=data.std(axis=0,ddof=1)/sqrt(reps)
    z=(avg-exact)/se
    assert max(abs(z))<5
    print(n,t,reps,"full circuits. Expected versus sampled mean square, standard errors from prediction")
    for j in range(2*t):
        print("%d %-5s %.7f %.7f % .3f"%(1+j//2,["old","fresh"][j%2],exact[j],avg[j],z[j]))

def main():
    for n in [5,7]:
        a=power(n,n)
        print("Body",n,"fraction of final variance supported solely on this entrant / including it")
        for e in range(1,n+1):
            v=kernel(n,e)*a[::2**(n-e)]
            print(e,"%.7f %.7f"%(v[1]/v.sum(),v[1::2].sum()/v.sum()))
    for j in range(2):
        f=np.zeros((4,2))
        f[[0,1 if j==0 else 2]]=np.eye(2)/sqrt(2)
        a=pauli_power(insertions(f,np.eye(4),2,j),2)
        assert np.allclose(a,[4,0,12,0] if j==0 else [4,12,0,0])
        x,y=[sqrt(one(2,2,a,e)) for e in [1,2]]
        assert (x>y)==(j==0)
        print("Polarized entrant",j+1,"RMS %.8f %.8f"%(x,y))
    direct(2,2,512)
    direct(3,2,384)
    direct(3,3,384)

if __name__=="__main__":main()
