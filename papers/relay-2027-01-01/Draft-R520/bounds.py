"""Conservative windows from Return.md and Pair.md. No rounding toward acceptance."""
import math as m

def positive(delta,d=4):
    N=d*(d+1)
    if not (d>=2 and 0<=delta<1/N):return None
    f=d*(d*d-1)/2
    k=m.sqrt(-2*m.log1p(-N*delta)/3)
    H=(d+2)*max(1.5+k,3*k)*k*k
    q=12*(1-4/d**2)*H/f
    if q>=1:return None
    lost=q/(1+m.sqrt(1-q))
    b=m.sqrt(2*N*delta)+(3+3*k+k*k)*k
    if 3*b+3*m.sqrt(2*lost)>=2:return None
    v2=2*(H/2+f*lost)/d
    if v2>=1:return None
    a=m.sqrt(2*v2/(1+m.sqrt(1-v2)))
    w=b+3*a
    if w>=2:return None
    eta=2*m.asin(w/(2*m.sqrt(2)))
    return dict(k=k,H=H,a=a,w=w,rho=k+a+w/(1+2*m.cos(eta/3)))

def channel(delta):
    if not (0<=delta<=1/80):return None
    e=5*delta/4
    theta=2*m.asin(m.sqrt(e/(1+m.sqrt(1-e))))
    return 2*m.sin(theta/3)

def geom(n,k):
    return sum((1+k)**i for i in range(n))

def pair_frobenius(k,rho,delta_c,bal=0.0,c_score=0.0):
    # k bounds excess operator norm, rho bounds Frobenius rounding error.
    if min(k,rho,delta_c,bal,c_score)<0:raise ValueError('nonnegative bounds required')
    if bal+rho/4>=3/16:return None
    z=m.sqrt(40*delta_c)+geom(4,k)*rho
    if z>=m.sqrt(32):return None
    u=z*z/32
    if c_score+geom(2,k)*rho/4>=1-u:return None
    W=u/(1+m.sqrt(1-u))
    turn=m.acos(1/3)
    C=2/m.cos((m.pi-turn)/4)
    step=rho+C*m.sqrt(W)
    return dict(W=W,step=step,twirl=step*(geom(2,k)+2*geom(5,k))/4)

def pair(delta,bal=0.,c_score=0.,cp=False):
    if cp:
        B=channel(delta)
        if B is None:return None
        if bal+B/2>=3/16:return None
        z=m.sqrt(40*delta)+8*m.sqrt(2)*B
        u=z*z/32
        if c_score+B>=1-u:return None
        W=u/(1+m.sqrt(1-u))
        step=B+2*m.sqrt(W)/m.cos((m.pi-m.acos(1/3))/4)
        return dict(W=W,step=step,twirl=3*step)
    D=positive(delta)
    if D is None:return None
    return pair_frobenius(D["k"],D["rho"],delta,bal,c_score)

if __name__=='__main__':
    assert positive(0)['rho']==channel(0)==0
    for d in [2,3,4,5,8,16]:
        prev=0.
        for i in range(1,51):
            error=1e-10*i
            cur=positive(error,d)
            if cur is None:break
            assert cur['rho']>prev
            prev=cur['rho']
    print("Common error in three returns. Single and four-word average bounds have different norms.")
    print("delta     single F     avg HS      single diamond    avg diamond")
    def val(obj,key):return '  --    ' if obj is None else f'{obj[key]:.7f}'
    for e in [1e-10,1e-8,1e-7,1e-6,1e-5,1e-4,.001,.01,.0125]:
        print(f"{e:<9g} {val(positive(e),'rho'):>9}   {val(pair(e),'twirl'):>9}   {channel(e):>14.7f}     {val(pair(e,cp=True),'twirl'):>10}")
    for cp in [False,True]:
        assert pair(0.,cp=cp)['twirl']==0
        assert pair(0.,bal=3/16,cp=cp) is None
        assert pair(0.,c_score=1,cp=cp) is None
    assert positive(.05) is None
    assert channel(.012501) is None
    print("Out-of-window, trivial and unbalanced controls rejected.")
