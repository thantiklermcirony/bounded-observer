"""Check the finite matrices behind the asymptotic record theorem."""
import numpy as np
from math import sqrt,comb,floor
from scipy.linalg import eigvalsh,eigvalsh_tridiagonal
from edge import edge

def poly(x,j,n,p):
    # Definition by the power series, including x=-1
    def choose(m,k):return (-1)**k if m==-1 else comb(m,k)
    a=sqrt((1-p)/p)
    return sum(choose(x,i)*choose(n-x,j-i)*(a**i)*(-1/a)**(j-i)
               for i in range(j+1))/sqrt(comb(n,j))

def matrices(n,k,p):
    a=sqrt((1-p)/p);b=1/a
    j=np.arange(k+1)
    J=np.diag(p-(2*p-1)*j/n)
    c=np.diag(np.sqrt(p*(1-p)*(j[1:])*(n-j[1:]+1))/n,1)
    R=np.diag(np.sqrt(j[1:]/(n-j[1:]+1)),1)
    return J+c+c.T,np.linalg.solve(np.eye(k+1)+a*R,np.eye(k+1)-b*R),R

def test():
    count=0
    for n in range(3,11):
        for k in range((n-1)//2+1):
            for num,den in [(3,5),(3,4),(9,10)]:
                p=num/den
                M=np.array([[poly(x,j,n,p) for j in range(k+1)] for x in range(-1,n+1)])
                J,T,R=matrices(n,k,p)
                assert np.max(abs(M[1:]@T-M[:-1]))<1e-8
                w=np.array([comb(n,i)*p**i*(1-p)**(n-i) for i in range(n+1)])
                assert np.allclose((M[1:].T*w)@M[1:],np.eye(k+1))
                assert np.allclose((M[1:].T*w*np.arange(n+1)/n)@M[1:],J)
                optimum=float(edge(n,2*k+1,num,den)[0])/n
                assert optimum<=eigvalsh(J)[0]+1e-10
                S=(T+T.T)/2
                if eigvalsh(S)[0]>1e-8:
                    assert eigvalsh((J@T+T.T@J)/2,S)[0]<=optimum+1e-10
                count+=1
    print(count,"finite checks of coefficients, shift, compressed multiplication and exact ratios")

def ell(p,u):return (sqrt(p*(1-u))-sqrt((1-p)*u))**2
def limit(p,v):
    return ell(p,v/2) if v<=2*(1-p) else (2*p-1)*(1-v)

def squares(n,t,p):
    k=(t-1)//2
    if k==0:return p
    j=np.arange(k+1)
    return eigvalsh_tridiagonal(p-(2*p-1)*j/n,
        np.sqrt(p*(1-p)*j[1:]*(n-j[1:]+1))/n,select='i',select_range=(0,0))[0]

def bracket(n,t,p):
    # Bounds on L/n, with downward integer rounding relaxed.
    l=max(0,min(t-1,round((t-2*(1-p)*n)/(2*p-1))))
    high=(n-l)/n*squares(n-l,t-l,p)
    low=((2*p-1)*(n-t+1)-1)/n
    k=t//2
    if k<(1-p)*n and k<=360:
        J,T,R=matrices(n,k,p)
        S=(T+T.T)/2
        if eigvalsh(S)[0]>1e-8:
            low=max(low,eigvalsh((J@T+T.T@J)/2,S)[0]-1/n)
    assert low<=high+1.e-10
    return low,high

if __name__=='__main__':
    test()
    print("n   p   fraction   numerical lower and upper bounds on guaranteed fraction   asymptotic")
    for p,v in [(.75,.10),(.75,.15),(.75,.5),(.9,.35),(.9,.4)]:
        for n in [200,1000,4000]:
            low,high=bracket(n,round(v*n),p)
            print("%4d %.2f %.2f  %.6f  %.6f   %.6f"%(n,p,v,low,high,limit(p,v)))
    print("individual p, limiting critical size")
    for p in (.55,.6,.7,.75,.8,.85,(1+sqrt(.5))/2,.9,.95):
        d=2*p-1
        a=1-2*sqrt(p*(1-p)) if d*d<.5 else 1-1/(2*d)
        assert abs(limit(p,a)-.5)<1e-13
        print("%.6f %.8f"%(p,a))
