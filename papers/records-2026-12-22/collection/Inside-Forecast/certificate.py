"""Autonomous meter certificate using real ball endpoints. No trajectory sampling."""
from flint import arb as F, ctx
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'Whole'))
from check import A,B,C,M,R,Y,m
ctx.prec=128
ZERO=F(0)
ONE=F(1)
root2=F(2).sqrt()
beta=F('1e-6')
W0=F(10)**5
Wbudget=F(2)/3*beta**2*W0
TINY=F('1e-24')
Sm=3*(2*root2-1)
Sr=F(15)/2
scale=C**4/R**3
def force(q):
    assert q>=0
    z=((q+TINY)*scale).sqrt().sqrt()
    return Sm+(Sr-Sm)/(1+2*z*(1+z).root(3))-37*A*q/(1+F(19)/2*A*q)
def show(name,*args):
    print(name,*[v.str(9,radius=False) for v in args])
def expansion(Y,verbose):
    assert Sm>F(74)/19 and Sr>Sm and A>0 and B>0 and R>0
    assert Sr/(3*A.sqrt())<89 and 2/(3*B.sqrt())<91
    assert 89*91<10000 and W0-10000*Sr>0
    h=(A+C*Y**3+R*Y**4+Wbudget).sqrt()/m
    d=1/(1-3*h*h).sqrt()
    s=F(3)/2*h*d
    I=((A+Wbudget+M*Y**3)*Y.log()+B*Y**3/3+R*Y**4/4)/m**2
    L=F(3)/2*(h*d+2*I*d**3)/(1-s)
    assert h<F('.0032') and s<F('.0048') and L<F('.0049')
    if verbose: show('meter contribution to H^2 bound, h, s, I, L',Wbudget,h,s,I,L)
    lo=(-L).exp()/(1+s)
    hi=L.exp()/(1-s)
    assert lo>F('.9902') and hi<F('1.0098')
    assert (hi+Wbudget/A).sqrt()<F('1.005') and lo.sqrt()>F('.995')
    if verbose: show('global H ratio',lo.sqrt(),(hi+Wbudget/A).sqrt())
    return d,L
def D2(y):
    return A+(C+R*y)*y**3
def grid(n,Y=Y,verbose=True):
    d,L=expansion(Y,verbose)
    delta=F(2).log()/n
    end=int(((Y/2).log()/delta).ceil().unique_fmpz())
    assert Y*(-end*delta).exp()>F('1.99')
    assert Y*(-(end-1)*delta).exp()>2 and Y*(-end*delta).exp()<2
    assert 3*C*F('1.99')**3>F('2.2')*(A+C*F('1.99')**3)
    assert Sr/F('.995')<2*(3+F('1.1')) and 2/F('.995')<F('2.2')
    w=(-3*delta).exp()
    k=(1-w)/3
    y=[Y*(-i*delta).exp() for i in range(end+n+1)]
    D=[D2(t).sqrt() for t in y]
    inv=[1/z for z in D]
    c=[ZERO]
    for val in inv:
        c.append(c[-1]+val)
    cells=[]
    for i in range(end):
        # Allow final step clipped to y=2.
        s=F(3)/2*(F('1.005')*D[i]/m)*d
        s=s.min(F('.0048'))
        lo=(-L).exp()/(1+s)
        hi=L.exp()/(1-s)
        low=lambda t:(A+(B+M*lo+R*t)*t**3).sqrt()
        high=lambda t:(A+Wbudget+(B+M*hi+R*t)*t**3).sqrt()
        a=(1/high(y[i])).lower()
        b=(1/low(y[i+1])).upper()
        # For t anywhere in this step, T(t) lies in [T_lo,T_hi].
        tl=(delta*(c[i+n]-c[i])).lower()
        th=(delta*(c[i+n+2]-c[i+2])).upper()
        # True H envelope for the entire future doubling, clipped at y=1.
        frac=(M/(C+R*y[i+1]/2)).min(ONE)
        l=(1-(1-lo)*frac).sqrt().lower()
        u=(1+(hi-1)*frac+Wbudget/A).sqrt().upper()
        cells.append((a,b,tl,th,l,u,y[i+1],y[i]))
    return cells,delta,w,k,inv
def propagate(data,start,blank=True,constant=None,reverse=-1,detail=False):
    G,delta,w,k,inv=data
    ql,pl,qh,ph=ZERO,ZERO,ZERO,ZERO
    # Outer hull only for reachable states with energy <= W0, hence Q>=0.
    if not blank: qh,pl,ph=inv[start]**2,-2*inv[start],2*inv[start]
    for i in range(start,len(G)):
        a,b,tl,th,l,u,yl,yh=G[i]
        if i==reverse: pl,ph=-ph,-pl
        # Throughout the step Q>=0 and p cannot become more negative
        # than min(pl,0), and f is always in (0,7.5].
        pm=pl.min(ZERO)
        pp=ph.max(ZERO)+Sr*b*delta
        qm=(ql+pm*b*delta).lower().max(ZERO)
        qp=(qh+pp*b*delta).upper()
        fl,fh=(force(qp),force(qm)) if constant is None else (constant,constant)
        nl=(w*pl+k*a*fl).lower()
        nh=(w*ph+k*b*fh).upper()
        # The exponential comparison curves are monotone within each step.
        ll=pl.min(nl).lower()
        hh=ph.max(nh).upper()
        ql=(ql+delta*(ll*a).min(ll*b)).lower().max(ZERO)
        qh=(qh+delta*(hh*a).max(hh*b)).upper()
        pl,ph=nl,nh
        left=(ll*l/th).min(ll*u/tl).lower()
        right=(hh*u/tl).max(hh*l/th).upper()
        if detail:
            yield i,qm,qp,ll,hh,tl/u,th/l,yl,yh,left,right
        else:
            yield i,left,right
def bounds(data,n,start,blank=True,constant=None):
    # Min and max over the entire remainder after each delay.
    rows=list(propagate(data,start,blank,constant))
    a,b=rows[-1][1:]
    out={}
    for i,x,y in reversed(rows):
        a=a.min(x).lower(); b=b.max(y).upper()
        if (i-start)%(n//2)==0: out[(i-start)//(n//2)]=(a,b)
    return out
def trials(n):
    data=grid(n)
    G=data[0]
    print('grid',n,'cells per doubling, active cells',len(G))
    v=bounds(data,n,0,True)
    for j in (1,2,3,4,5,6,7,8,10):
        show('blank '+str(j),*v[j])
    ext={}
    for start in range(0,len(G),n):
        q=bounds(data,n,start,False)
        for j,(a,b) in q.items():
            if j not in ext: ext[j]=a,b
            else:ext[j]=(a.min(ext[j][0]),b.max(ext[j][1]))
    for j in (2,3,4,5,6,7,8,10):
        show('post-flip outer hull '+str(j),*ext[j])
    # j counts half-doublings. At most one extra doubling to reach a restart.
    assert n==2048
    for row,tol in [(v[4],'.007'),(ext[4],'.017'),(ext[6],'.008')]:
        assert row[0]>1-F(tol) and row[1]<1+F(tol)
    simple={}
    for i,x,y in propagate(data,0,constant=ONE):
        if i in (2*n,14*n,len(G)-1):
            simple[i]=(x,y)
            show('unit drive '+str(i),x,y)
    a=simple[2*n][1]
    b=simple[len(G)-1][0]
    assert (b-a)/(b+a)>F('.28')
    show('constant gain worst error lower bound',(b-a)/(b+a))
if __name__=='__main__':
    if not __debug__: raise RuntimeError("Run with assertions")
    trials(int(sys.argv[1]) if len(sys.argv)>1 else 2048)
