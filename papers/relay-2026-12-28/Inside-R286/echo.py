"""One reflection on both sites. The blank is 01. Direct matrices vs the
charged-sector reduction, all offsets included. Only NumPy is required.
"""
import numpy as np
from math import pi,sqrt,cos,log,ceil,exp
from functools import lru_cache

e=(-1,0,0,1)
def close(a,b,atol=2e-11):
    assert np.max(np.abs(a-b))<atol

def profile(s):
    return np.sqrt(2/(s+2))*np.sin(pi*np.arange(1,s+2)/(s+2))

def lam(s):
    return cos(pi/(2*(s+2)))**2

def gate(s):
    h=profile(s)
    A=np.zeros((4*(s+1),s+1))
    for i in range(s+1):
        for a,x in enumerate(e):
            j=i-x
            if 0<=j<=s:A[4*j+a,i]=sqrt(h[j]/(4*lam(s)*h[i]))
    B=np.eye(len(A))[:,1::4]
    V=B-A
    V/=np.linalg.norm(V,axis=0)
    U=np.eye(len(A))-2*V@V.T
    q=np.array([i+k for i in range(s+1) for k in e])
    close(U@U,np.eye(len(A)))
    close(U@B,A)
    close((q[:,None]-q)*U,0.)
    return U.reshape(s+1,4,s+1,4)

def sliced(s,q):
    # Basis order by increasing first charge.
    p=np.arange(max(0,q-s),min(s,q)+1)
    ix=p*(s+1)+q-p
    h=profile(s)
    d=np.sqrt(h[p]/h[q-p])
    r=s-abs(q-s)
    v=np.arange(1,r+2)
    X=sqrt(2/(r+2))*np.sin(pi*np.outer(v,v)/(r+2))
    vals=np.cos(pi*v/(2*(r+2)))**2/lam(s)
    return ix,d,X,vals

def sector(s,q,t):
    _,d,X,vals=sliced(s,q)
    if q==s:vals[0]=1.
    return d[:,None]*((X*(vals**t))@X.T)/d

def dense(s):
    U=gate(s)
    # Sum over the actual letter handed from site one to site two.
    K=np.einsum('bxj,cix->bcji',U[:,:,:,1],U[:,1,:,:]).reshape((s+1)**2,-1)
    h=profile(s)
    wave=np.fliplr(np.diag(h)).ravel()
    close(K@wave,wave)
    full=np.zeros_like(K)
    p=0
    for q in range(2*s+1):
        ix,d,X,val=sliced(s,q)
        full[np.ix_(ix,ix)]=sector(s,q,1)
        close(np.linalg.matrix_power(K[np.ix_(ix,ix)],9),sector(s,q,9))
        u=abs(s-q)
        assert d.max()/d.min()<=u+1+1e-11
        if u:
            v=d*X[:,0]
            close(K[np.ix_(ix,ix)]@v,lam(s-u)/lam(s)*v)
        p+=len(ix)
    assert p==(s+1)**2
    close(K,full)
    residual=K.T@K
    assert np.linalg.eigvalsh(residual)[-1]<1+1e-12
    # Explicit full two-contact map and no-return norms for all columns.
    W=np.einsum('bxj,cyix->bcyji',U[:,:,:,1],U).reshape(-1,(s+1)**2)
    close(W.T@W,np.eye((s+1)**2))
    target=np.zeros((s+1,s+1,4))
    target[:,:,1]=wave.reshape(s+1,s+1)
    close(W@wave,target.ravel())
    close(np.sum(h**4),1.5/(s+2))
    return W.size

def dark(s,t):
    # Matched classical mixture pass probability.
    _,d,X,vals=sliced(s,s)
    vals[0]=1.
    return float((profile(s)**2) @ ((X*X) @ (vals**(2*t))))

def known(s,t):
    return (cos(pi/(s+2))**2/lam(s))**(2*t)

def wrong(s,t):
    return max(float(np.linalg.norm(sector(s,s-u,t),2)**2) for u in range(1,s+1))

def needed(s,func):
    m,n=0,1
    while func(s,n)>.05:n*=2
    while n-m>1:
        t=(m+n)//2
        if func(s,t)>.05:m=t
        else:n=t
    assert func(s,n)<=.05<func(s,n-1)
    return n

def least(s):
    return needed(s,known),needed(s,wrong)

def bound(s,t,u):
    return (1+u)**2*exp(-pi*pi*u*t/(s+2)**3)

if __name__=='__main__':
    print("Two-site unitaries through width 10, full columns and all total charges.")
    print("Matrix entries checked in the two-site maps",sum(dense(s) for s in range(1,11)))
    print("Width   95% known total   wrong total    scaled wrong     mixture limit")
    for s in (1,2,3,4,6,8,10,12,16,24,32,48,64):
        a,b=least(s)
        for t in (1,a,b):
            for u in range(1,s+1):
                m=np.linalg.norm(sector(s,s-u,t),2)**2
                assert m<=bound(s,t,u)+2e-11
        print("%4d %14d %13d %17.8f %17.8f"%(s,a,b,b/(s+2)**3,1.5/(s+2)))
    print("Limiting coefficients %.9f %.9f"%(2*log(20)/(3*pi*pi),log(20)/pi**2))
    print("S=4     T   dephased pass    worst orthogonal known total    wrong total")
    for t in (0,1,2,4,8,16,32,64,128):
        print("%9d %16.9f %25.9f %23.9f"%(t,dark(4,t),known(4,t),wrong(4,t)))
