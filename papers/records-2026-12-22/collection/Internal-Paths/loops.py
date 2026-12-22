"""Two candidate determinant laws. Compare exact characters and physical endpoint programs."""
from itertools import product
from math import pi
import numpy as np
from scipy.linalg import expm
from equilibrium import adj, K, E, model, thermal, Xclose
from power import threshold

def phase(q,n):
    return np.exp(2j*pi*q/n)
def center():
    for N in (6,10,60):
        table={}
        for size in [3,2]:
            shared=set()
            for k,s in product(range(N),[0] if size==3 else [0,1]):
                A,B,C,D=(2*k,-3*k,k,6*k) if size==3 else (k,k+s*(N//2),-2*k+s*(N//2),-2*k)
                assert (A+B+C)%N==0
                zero=(A-2*C)%N==0 and (2*A-2*B)%N==0
                assert zero==((10*k if size==3 else 5*k)%N==0)
                if zero:shared.add(tuple(x%N for x in (A,B,C,D)))
            table[size]=shared
        assert table[2]==table[3]
        print('central grid',N,'shared rows',len(table[3]))
# Rows order: u=A^2, v=A on both copies, r=reverse D, t=D reverse A.
terms=[(-5,1,1),(1,2,2),(-4,3,3),(2,0,1),(2,0,2),(-4,1,2),(-4,0,3),(12,1,3)]
def score(a,b,d):
    w=np.array([b,a*a,d.conjugate(),d*a.conjugate()])
    g=np.real(w[:,None]*w.conj()[None,:])
    delta=sum(k*g[i,j] for k,i,j in terms)
    Xclose(delta,abs(b-2*a*a+d.conjugate())**2-abs(b-3*a*a+2*d*a.conjugate())**2)
    return delta
def full():
    for N in [10,17]:
        for n in [2,3]:
            count=0;zeros=0;best=20
            for idx in product(range(N),repeat=n):
                A=phase(np.array(idx),N)
                d=np.prod(A) if n==3 else np.prod(A).conj()
                val=score(A.mean(),(A**2).mean(),d)
                common=len(set(idx))==1 and (5*idx[0])%N==0
                if common:
                    zeros+=1; Xclose(val,0)
                else:
                    correct=val if n==3 else -val
                    assert correct>1.e-11
                    best=min(best,correct)
                count+=1
            print('eigen grid',N,'size',n,'ordered',count,'shared rows',zeros,'smallest nonzero %.9g'%best)
def scalar(x):return np.array([[x]],complex)
def programs(x,y,d):
    return [[scalar(i) for i in pair] for pair in [(x,x),(x,y),(d.conjugate(),1),(d,x.conjugate())]]
def energy(A):
    n=len(A)
    d=np.prod(A) if n==3 else np.prod(A).conjugate()
    h=thermal(2,12)[0]
    expected=score(np.mean(A),np.mean(A**2),d)
    vals=[]
    # The diagonal loop eigenvalues split the four-copy data register into
    # n^4 equiprobable 18-dimensional sectors. Solve each full clock block.
    for k,i,j in terms:
        total=0
        for x,y,z,w in product(A,repeat=4):
            u=programs(x,y,d)[i];v=programs(z,w,d)[j]
            H,S,g=model(u,v)
            state=expm(-12*H)
            signal=np.trace(state[-len(S):,-len(S):]@S).real / np.trace(state).real
            Xclose(signal,h*g)
            total+=signal
        vals.append(k*total/n**4)
    Xclose(sum(vals),h*expected)
    print('dense size',n,'joint dimension',18*n**4,'score %.9f raw %.9f'%(expected,sum(vals)))
def counter():
    A=np.diag([-1.,-1.,1.]);B=E(2);C=K(A,B)
    tau=lambda M:np.trace(M)/len(M)
    first=(tau(A)*tau(C@C).conjugate()-tau(A@A)*tau(B@B).conjugate()).real
    Xclose(first,-4/3)
    print('three-colour noncentral trap: central-only score %.9f'%first)
    energy(np.diag(A))
    energy(np.array([1.,-1.]))
    energy(np.array([phase(1,5)]*2))
    # Equiprobable programs, flip the sign for program 2.
    # Uniform central phases have mean contrast +1 or -1 respectively.
    c,_,_=thermal(2,12)
    from equilibrium import modes
    a,u,b,v=modes(2)
    za=np.exp(-12*a);zb=np.exp(-12*b)
    live=(za@u+zb@v)/(za.sum()+5*zb.sum())
    p=(live+c/2)/2
    q=(live-c/2)/2
    m,r,s=threshold(p,q,.05)
    print('central uniform sign probabilities %.9f %.9f %.9f'%(p,q,1-p-q))
    print('5 percent threshold',m,'earlier %.9f at threshold %.9f'%(r,s))
if __name__=='__main__':
    center()
    full()
    counter()
