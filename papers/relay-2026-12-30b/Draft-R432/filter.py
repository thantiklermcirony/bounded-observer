"""Small dense examples. Gauss quadrature checks integrals for specified H only."""
from functools import reduce
from itertools import product
import numpy as np
from scipy.linalg import expm

I, X, Y, Z = np.eye(2), np.array([[0,1],[1,0]]), np.array([[0,-1j],[1j,0]]), np.diag([1,-1])
def kron(*args):
    return reduce(np.kron, args)
def norm(a):
    return np.linalg.norm(a)/np.sqrt(a.shape[-1])
def inner(a,b):
    return np.trace(a.conj().T@b).real / a.shape[-1]
def comm(h,a):
    return 1j*(h@a-a@h)
def quad(h,n):
    x,v=np.polynomial.legendre.leggauss(n)
    return (x+1)*h/2,v*h/2

def kernels(h,omega,n):
    t,z=quad(h,n)
    q=t[:,None]*omega
    p=np.column_stack((np.ones(n),np.cos(q),np.sin(q)))
    dp=np.column_stack((np.zeros(n),-omega*np.sin(q),omega*np.cos(q)))
    b=t*(h-t)
    M=(p.T*(z*b))@p
    v=np.linalg.solve(M,np.r_[1,np.ones(len(omega)),np.zeros(len(omega))])
    w=b*(p@v)
    dw=(h-2*t)*(p@v)+b*(dp@v)
    assert np.max(abs((w*z)@p-M@v))<1e-11
    return t,z,w,dw

axes=[kron(a,I) for a in [X,Y,Z]]+[kron(I,a) for a in [X,Y,Z]]
strings=[kron(*a) for a in product([I,X,Y,Z],repeat=2)]
def score(K,H,h,t,z,w,dw):
    ds=len(H)//4
    vals,V=np.linalg.eigh(H)
    lift=lambda a:kron(a,np.eye(ds))
    change=lambda a:V.conj().T@lift(a)@V
    gaps=vals[:,None]-vals[None,:]
    e=np.exp(1j*t[:,None,None]*gaps)
    sproj=np.einsum('t,tij->ij',z*w,e)
    dproj=-np.einsum('t,tij->ij',z*dw,e)
    lag=np.abs(t[:,None]-t[None,:])
    # Explicit positive-lag correlations, separate from operator norm evaluation.
    cos=np.cos(lag[:,:,None]*gaps.flatten())
    a=b=meas=weight=0.
    S=[]
    for A in axes:
        B=comm(K,A)
        m=change(A)
        u=sproj*m
        d=dproj*m
        S.append(V@u@V.conj().T)
        a+=norm(u-m)**2
        b+=norm(d-change(B))**2
        assert norm(d-1j*gaps*u)<3e-9
        yy=abs(m)**2/len(H)
        f=np.einsum('tij,ij->t',e.real,yy)
        fl=cos@yy.flatten()
        meas+=1+h*h*norm(B)**2-2*(z*w)@f
        meas+=(z*w)@fl@(z*w)+h*h*(z*dw)@fl@(z*dw)
        for D in strings:
            c=inner(D,B)
            if abs(c)<1e-12:
                continue
            fd=np.einsum('tij,ij->t',e,m*change(D).conj()).real/len(H)
            meas+=2*h*h*c*(z*dw)@fd
            weight+=abs(c)
    assert abs(meas-a-h*h*b)<8e-10,(meas,a,b)
    u=z@abs(w)
    v=z@abs(dw)
    lam=len(axes)*(2*u+u*u+h*h*v*v)+2*h*h*weight*v
    return np.sqrt(a),np.sqrt(b),meas,lam,S

def swap(K,H,h,result,times):
    a,b,_,_,S=result
    d=len(H)
    eye=np.eye(4*d)
    L=kron(H,np.eye(4))+kron(np.eye(d),K)
    ref=kron(K,np.eye(d))+kron(np.eye(d),K)
    r=eye+sum(kron(A,np.eye(d//4),A) for A in axes)/2
    rt=eye+sum(kron(s,A) for s,A in zip(S,axes))/2
    g=np.pi/2
    W=expm(1j*g*(r-2*eye))
    T=expm(1j*g*(rt-2*eye))
    M=np.linalg.norm(comm(ref,r),ord=2)
    k=np.ptp(np.linalg.eigvalsh(K))
    assert norm(comm(ref,W))<1e-11
    assert abs(norm(rt-r)-a/2)<1e-10
    assert norm(T-W)<=g*a/2+1e-10
    assert norm(comm(L,T))<=g*(b+(k+g*M)*a)/2+1e-8
    largest=0.
    for t in times:
        U=expm(1j*t*H)
        V=expm(1j*t*K)
        bound=g*np.hypot(2+(k+g*M)*abs(t),t/h)*np.hypot(a,h*b)
        for x in strings:
            y=kron(x,np.eye(d//4))
            obs=norm(U@y@U.conj().T-kron(V@x@V.conj().T,np.eye(d//4)))
            largest=max(largest,obs)
            assert obs<=bound+2e-9
    return largest

def main():
    h=np.pi
    K=kron(Z,Z)
    args=kernels(h,np.array([2.]),160)
    base=kron(K,I)+37*kron(I,I,X)
    print("proposal ZZ, window pi. Direct norms versus signed positive-lag score.")
    print("coupling        score        maximum tested active discrepancy")
    for eps in [0.,0.1,0.01,0.001,0.0001]:
        H=base+eps*kron(Y,X,X)
        ans=score(K,H,h,*args)
        if eps==0:
            assert abs(ans[2])<1e-10
            print("Approximate absolute sampling mass",round(ans[3],3))
        else:
            assert ans[2]>0
        err=swap(K,H,h,ans,[-.31,.23,1.1,7])
        print(f"{eps:.4f}         {abs(ans[2]):.8f}        {err:.8f}".replace("-0.00000000","0.00000000"))
    # Oscillatory alternative, in a different spectator direction.
    H=base+0.7*kron(Z,Y,Z)+0.4*kron(I,I,Z)
    vals=[score(K,H,h,*kernels(h,np.array([2.]),n)) for n in [224,280]]
    assert abs(vals[0][2]-vals[1][2])<2e-9
    assert vals[0][2]>0
    print("Noncommuting spectator, two quadrature orders agree. Score",round(vals[0][2],7))
    # A field with reversed sign needs signed singleton cross responses.
    K=kron(Z,I)
    rev=score(K,-K,h,*args)
    assert abs(rev[2]-32*h*h)<1e-8
    print("Reversed field score divided by pi squared",round(rev[2]/h**2,4))
    print("All 16 active strings, 4 lags, 5 spectator models passed the swap bound.")
    print("Quadrature is a check on chosen matrices, not a uniform rule for unknown motion.")
if __name__=="__main__":
    main()
