"""Certified sufficient costs. All checks use integers and rational numbers."""
from fractions import Fraction as Q
from math import isqrt,factorial

def clocks(m):
    N=(100*m+5)**3
    K=3*N
    L=isqrt(K-1)+1
    A=40000000*m*L
    U=2500*N+4*K*m*A+100*K
    T=70+512*K
    P=2*T
    B=1+T*U
    R=T*(2*B+1)*U
    d=P*R*10**6*(1+U)
    return N,K,L,A,U,T,P,B,R,d

def cost(m):
    N,K,L,A,U,T,P,B,R,d=clocks(m)
    pi=Q(22,7)
    b=Q(1,1000*m*L)
    assert K<=L*L and 64*pi*Q(237,2)<25000
    assert 25000*pi/(2*b)<A and K*b*b*m*m<=Q(1,10**6)
    # finite band and accuracy
    width=Q(P,d+1)
    err=R*width
    assert err*(1+U)<Q(1,10**6)
    W=(K+1)*2*pi*d/P
    # Interaction energy at end, after gates. Clocks all outside ideal gate supports.
    bad=err+width
    # sum of supports weighted by coefficient bounds, leakage per local term
    assert U*bad<Q(2,10**6)
    hard=Q(1,3)*Q(1,5)-err
    Efinal=hard/4-2*(U*bad)**2-U*bad**2
    loss=Efinal-U*width**2
    assert loss>Q(16,1000)
    assert W<7*(K+1)*d//P+1
    print('mesh 1/'+str(m),'site bound',K,'duration',T,'d digits',len(str(d)),'clock bits',(d-1).bit_length())
    print('sufficient levels',d)
    print('total free clock energy below',7*(K+1)*d//P+1,'in inverse length units')
    print('net clock loss lower bound x1e6',int(loss*10**6))

def hoeffding(n,e,mult=1,scale=2):
    x=n*e**2*scale
    assert sum(x**i/factorial(i) for i in range(36))>200*mult

if __name__=='__main__':
    piL,piH=Q(3),Q(22,7)
    assert 1/(8*piL*piL)+Q(15,28)/piL<Q(1,4)
    assert 1/(4*piL*piL)+Q(15,28)/piL<Q(1,4)
    # occupation in modes k >= 1/2
    hard=(Q(113,100)-Q(80,384)/piL)/4
    assert hard>Q(1,4) and 1/(1+hard)<Q(4,5)
    for m in (1,2,4,8,16):cost(m)
    eps=Q(2,10**6)
    p=Q(1,2)+Q(52788,4000000)-eps
    ceiling=Q(1,2)+eps
    t=Q(5065,10000)
    assert min(t-ceiling,p-t)>Q(649,100000)
    hoeffding(65000,Q(649,100000))
    print('witness x1e6',int(p*10**6),'null max',int(ceiling*10**6),'trials 65000')
    assert Q(45135,100000)+eps<Q(452,1000)
    assert Q(5963,10000)-eps>Q(596,1000)
    hoeffding(1000,Q(68,1000))
    print('two carrier threshold 0.52, trials 1000')
    # two coordinates per setting, 52 delays at each of four offsets
    h=Q(6,10000)
    hoeffding(75000000,h,mult=416,scale=Q(1,2))
    phase=Q(3,1000)
    assert Q(142,100)*(h+2*eps)<Q(37,100)*(phase-phase**3/6)
    assert 376*34*phase<39 and 82-39>41
    print('full scan trials per signed setting 75000000, simultaneous error below 1/200')
