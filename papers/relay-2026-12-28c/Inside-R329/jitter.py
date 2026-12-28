"""Timing uncertainty variant of the 450-reading plan. Exact arithmetic."""
from rational import F, root_hi, tail
def check(j,eta,n):
    l=F(j,200)
    u=F(j+1,200)
    q=max(F(0),l-eta)
    Q=min(F(1),u+eta)
    r=root_hi((1-q)/2)
    k1=abs(F(885,10000)-r/2)+F(1,5000)
    k2=F(19,10000)
    s=root_hi(Q)/2
    M2=(s+k2)**2+(s+k1)**2+(k1+k2)**2
    E=max(0,F(66,100)-r-eta*(2*s+2*k1+2*k2))**2/M2
    assert 0<=E<=3
    return (1-E/3)**(3*n)*tail(u)
for denom,n in [(10000,100),(2000,100),(1000,100),(500,100),(200,100),(100,100),(100,200),(100,400)]:
    eta=F(1733,1000*denom)
    assert (eta*denom)**2>3
    risk,j=max((check(j,eta,n),j) for j in range(200))
    print("Timing 1/%d tick, %d integer trials per position. Risk <= %.9f, bin %d."%(denom,n,risk+F(1,10**9),j))
