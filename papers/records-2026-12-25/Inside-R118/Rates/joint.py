"""Exact brackets for the best two-copy joint error. NumPy merely suggests witnesses."""
import math
from fractions import Fraction as F
import numpy as np

def proposal(M,restore):
    # Try the face where the residual has the same list of energies as the input.
    # Every extra residual column is tested by the independent certificate.
    i=np.arange(M+3)[:,None]-np.arange(M+1)[None,:]
    A=.25*(i==0)+.25*(i==2)
    B=.5*(i==1)
    n=M+1
    v=np.sin(math.pi*(np.arange(n)+1.35)/(M+2.7))**4
    v/=sum(v)
    if restore:
        X=np.vstack((A,B))
        Y=np.vstack((A+B,A+B))
        Z=np.ones((1,n))
    else:
        O=np.zeros_like(A)
        X=np.block([[A,O],[B,O]])
        Y=np.block([[O,A+B],[O,A+B]])
        Z=np.kron(np.eye(2),np.ones(n))
        v=np.r_[v,v]
    ids=X.sum(axis=1)>0
    X,Y=X[ids],Y[ids]
    def state(v):
        u=X@v
        w=Y@v
        f=np.sqrt(u*w/2)
        g=(X.T@(f/u)+Y.T@(f/w))/2
        D=X/u[:,None]-Y/w[:,None]
        H=-(D.T*f)@D/4
        return g,H
    for _ in range(24):
        g,H=state(v)
        k=len(Z)
        step=np.linalg.solve(np.block([[H,Z.T],[Z,np.zeros((k,k))]]),np.r_[g,Z@v-1])[:-k]
        for j in range(25):
            s=v-step*2.**(-j)
            if min(s)>0:break
        assert min(s)>0
        v=(s+s[::-1])/2 if restore else np.r_[(s[:n]+s[:n][::-1])/2,(s[n:]+s[n:][::-1])/2]
        if max(abs(step))<2e-16:break
    a=[round(float(x)*10**22) for x in v]
    return a[:n],a[:n] if restore else a[n:]

def cert(a,b,restore):
    # Outward rounding of a linear upper bound on the fidelity amplitude.
    assert len(a)==len(b) and (not restore or a==b)
    assert all(type(x) is int and x>0 for x in a+b)
    M=len(a)-1
    scale=10**26
    def interval(x):
        k=math.isqrt((x.numerator*scale**2)//x.denominator)
        return F(k,scale),F(k+1,scale)
    g=[F(0)]*(M+1)
    h={i:F(0) for i in range(-2,M+3)}
    low=F(0)
    for n in range(M+3):
        d={n:F(1,4),n-1:F(1,2),n-2:F(1,4)}
        v=sum(t*b[j] for j,t in d.items() if 0<=j<=M)/sum(b)
        for parity in (0,1):
            row={j:t for j,t in d.items() if 0<=j<=M and (n-j)%2==parity}
            if not row:continue
            u=sum(t*a[j] for j,t in row.items())/sum(a)
            low+=interval(u*v/2)[0]
            U,V=interval(v/(2*u))[1]/2,interval(u/(2*v))[1]/2
            for j,t in row.items():g[j]+=U*t
            for j,t in d.items():h[j]+=V*t
    high=max(x+h[j] for j,x in enumerate(g)) if restore else max(g)+max(h.values())
    L,U=1-high**2,1-low**2
    assert 0<L<=U<1 and U-L<F(1,10**13)
    return L,U

def one():
    for M in range(1,201):
        K=M+2
        theta=math.pi/K
        c=math.cos(theta)
        r=(2/K)*np.sin(np.arange(1,K)*theta)**2
        q=np.convolve(np.sqrt(r),[.5,.5])**2
        u=q/sum(q)
        assert abs(sum(q)-(1+c)/2)<1e-13
        alt=u@((-1.)**np.arange(K))
        if M%2:
            assert alt<0 and abs(alt-(1-1/c)/K)<1e-13
        else:
            n=np.arange(M+1)
            d=(1-np.cos(2*(n+1)*theta)/c+(1-1/c)*(-1.)**n)/K
            assert min(d)>0 and abs(sum(d)-1)<1e-13
            assert max(abs(np.convolve(d,[.5,.5])-u))<1e-13
    print('One-copy parity identity and even-width witnesses checked for M = 1 to 200.')

def main():
    one()
    print('M     label + signal      label + signal + clock')
    for M in range(1,17):
        line=[]
        for restore in (False,True):
            a,b=proposal(M,restore)
            L,U=cert(a,b,restore)
            line.append(float(U))
            if M==8:
                s=10**14
                print('  M=8',('full' if restore else 'signal'),'error in units of 1e-14',int(L*s),int(U*s)+1)
                assert int(L*s)==int(U*s)
                assert L>F(5402521174377,10**15)
        assert line[1]>=line[0]-1e-14
        print('%2d    %.11f         %.11f'%(M,*line))
    print('32 intervals certified. All upper and lower endpoints differ by less than 1e-13.')
if __name__=='__main__':main()
