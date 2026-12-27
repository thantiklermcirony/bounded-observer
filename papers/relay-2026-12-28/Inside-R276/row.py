"""A deterministic row for the local partner problem. All means are calculated."""
import numpy as np
from math import sqrt,cos,sin
from itertools import combinations
from chain import kernel

P=np.array([np.eye(2),[[0,1],[1,0]],[[0,-1j],[1j,0]],np.diag([1,-1])],complex)
def hop(a):
    B=np.eye(4,dtype=complex)
    B[1:3,1:3]=np.array([[cos(a),1j*sin(a)],[1j*sin(a),cos(a)]])
    return B

def initial(N):
    U=np.eye(N,dtype=complex)
    for parity in (0,1):
        M=np.eye(N,dtype=complex)
        for j in range(parity,N-1,2):
            M[j:j+2,j:j+2]=hop(1)[1:3,1:3]
        U=M@U
    vals,V=np.linalg.eig(U)
    phase=np.angle(vals)
    assert min(np.diff(np.sort(phase)))>1.e-9
    V=np.linalg.qr(V[:,np.argsort(phase)[:N//2]])[0]
    phi=np.zeros(2**N,complex)
    for sites in combinations(range(N),N//2):
        phi[sum(1<<(N-1-i) for i in sites)]=np.linalg.det(V[list(sites)])
    assert abs(np.linalg.norm(phi)-1)<1e-12
    return phi

def act(op,j,N,x):
    v=x.reshape(2**j,4,-1)
    return np.einsum('ab,xby->xay',op,v).reshape(x.shape)

def row(n,t):
    phi=initial(n+1)
    R=np.eye(2**t,dtype=complex)
    for u in range(1,t+1):
        for j in range(u%2,n,2):
            age=u-j-2
            if age>=4:continue
            if age<0:g=hop(1)
            else:
                length=3*sqrt((n-j-1)/n)
                g=hop(1/max(1,length*min(1,(age+1)/3)))
                R=act(g,j,t,R)
            phi=act(g,j,n+1,phi)
    return phi.reshape(2**t,-1),R

def insertions(phi,R,t,place):
    f=np.moveaxis(phi.reshape((2,)*t+(-1,)),place,0).reshape(2,2**(t-1),-1)
    B=np.einsum("kji,ixw,jyw->kxy",P[1:],f,f.conj(),optimize=True)
    x=np.einsum("kab,lxy->lkaxby",P,B).reshape((12,)+(2,)*(2*t))
    x=np.moveaxis(x,[1,1+t],[1+place,1+t+place]).reshape(12,2**t,2**t)
    return R.conj().T@x@R

def pauli_power(Y,t):
    # Each matrix becomes its Pauli traces in lexicographic order.
    z=Y.reshape((12,)+(2,)*(2*t))
    v=z.transpose([0]+[i for j in range(1,t+1) for i in (j,j+t)]).reshape((12,)+(4,)*t)
    B=P.conj().reshape(4,4)
    for i in range(1,t+1):v=np.moveaxis(np.tensordot(B,v,axes=([1],[i])),0,i)
    assert abs(v.imag).max()<1.e-10
    a=(v.real**2).sum(axis=0)
    for i in range(t):
        a=np.stack([a.take(0,axis=i),a.take([1,2,3],axis=i).sum(axis=i)],axis=i)
    assert abs(a.sum()-2**t*np.linalg.norm(Y)**2)<1.e-8
    return a.ravel()

def global_swap(n,e,a):
    # Pauli Parseval for each contiguous window j..e and a two-copy swap.
    D=2**(n+2-e)
    values=[]
    for size in range(1,e+1):
        values.append(a[:2**size].sum()/2**size)
    v=values[-1]
    for j in range(1,e):
        d=2**(n+2-j)
        v=((d*d-16)*v+15*d*values[e-j-1])/(4*(d*d-1))
    return D*(v-a[0]/D)/(20*(D*D-1))

def power(n,t):
    phi,R=row(n,t)
    return np.mean([pauli_power(insertions(phi,R,t,j),t) for j in range(t)],axis=0)

def one(n,t,a,e,steps=5,pick="both",init=8):
    # All inputs later than e have identity on the backward path.
    A=a[::2**(t-e)]
    return A@kernel(n,e,steps,init,pick)/20

def main():
    for n in [5,7]:
        print("Body",n,"mean over ALL row sites, probe turns, body choices and gates.")
        print("look / emission     "+" ".join("%8d"%e for e in range(1,n+1)))
        for t in range(1,n+1):
            a=power(n,t)
            v=[]
            for e in range(1,t+1):
                x=one(n,t,a,e)
                y=one(n,t,a,e,None,init=None)
                assert abs(y-global_swap(n,e,a[::2**(t-e)]))<1.e-12
                assert x>=0
                v.append(sqrt(x))
            print("%2d                  "%t+" ".join("%8.6f"%x for x in v))
        print("Final time, comparison with whole live register mixed at each step")
        print("emission    old wire  fresh wire   combined  whole Haar   RMS ratio")
        for e in range(1,n+1):
            x,y,z=[sqrt(one(n,n,a,e,pick=p)) for p in ("old","fresh","both")]
            w=sqrt(one(n,n,a,e,None,init=None))
            print("%4d   "%e+" ".join("%10.7f"%q for q in [x,y,z,w,z/w]))
        print("Last / first ratio %.6f"%(v[-1]/v[0]))
        print("Aggregate %.7f"%sqrt(np.mean(np.square(v))))
        print("Full-register Pauli and swap recursions match.")

if __name__=="__main__":main()
