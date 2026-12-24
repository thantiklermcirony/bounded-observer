"""Enclose future light distance conditional on a three-component extrapolation."""
from pathlib import Path
from functools import lru_cache
from hashlib import sha256
import numpy as np
from flint import arb as R,ctx
ctx.prec=96
d=Path(__file__).resolve().parent
def read(f,h):
    raw=(d/(f+'.txt')).read_bytes()
    assert sha256(raw).hexdigest()==h
    return [v.split() for v in raw.decode().splitlines() if v and v[0]!='#']
obs=read('mean','9ac154ab583ce759c0f7eef3c978c7c70a6ead2d18774caceadf1a350a640585')
cov=read('cov','252a143274c8a07c78694c119617d36594f6d7965d00319ca611c6ffb886e509')
z=[R(s) for s,_,_ in obs]
Y=[R(s) for _,s,_ in obs]
V=[[R(e) for e in row] for row in cov]
I=range(13)
terms=[(i,j,V[i][j]) for i in I for j in I if not V[i][j].is_zero()]
pairs=[(1,2),(3,4),(5,6),(7,8),(9,10),(11,12)]
assert len(terms)==25
for i,j in pairs:
    assert cov[i][j]==cov[j][i] and V[i][j]<0
    assert V[i][i]*V[j][j]>V[i][j]**2 and V[i][i]>0
assert V[0][0]>0
assert [s[:2] for _,_,s in obs]==['DV','DM','DH','DM','DH','DM','DH','DM','DH','DM','DH','DH','DM']
budget=R('22.38')
rv=[(budget*V[i][i]).sqrt() for i in I]
# Simple ratio excludes x+y >= 3/4. Thus h has no divergence.
t=z[0]
DVmin=(t*(t/(1+t))**2/(1+t)**2).root(3)
assert (Y[11]-rv[11])*DVmin>(Y[0]+rv[0])/(1+R('.75')*((1+z[11])**3-1)).sqrt()
def point(t):
    return t**3-1,t**4-1
N=20
g=[R.legendre_p_root(N,i,weight=True) for i in range(N)]
def quad(grid):
    return [(w*(r-l)/2,*point((l+r+(r-l)*s)/2))
            for l,r in zip(grid,grid[1:]) for s,w in g]
nodes={}
for i in [0,1,3,5,7,9,12]:
    nodes[i]=quad([R(1)]+[R(y) for y in ['1.4','1.96','2.744'] if R(y)<1+z[i]]+[1+z[i]])
future=quad([R(j)/8 for j in range(9)])
def val(x,y,a,b):
    f=1/(1+x*a+y*b).sqrt()
    h=-f*f*f/2
    return f,h*a,h*b
err=R(0,R('0.0000001'))
def integ(x,y,table):
    s=t=u=R(0)
    for w,a,b in table:
        f,j,k=val(x,y,a,b)
        s+=w*f
        t+=w*j
        u+=w*k
    return (s+err,t+err,u+err)
def dv(v,h):
    a,b,c=v
    e,f,j=h
    t=(z[0]*a*a*e).root(3)
    return t,t*(2*b/a+f/e)/3,t*(2*c/a+j/e)/3

fclock=[(w*3*((l+r+(r-l)*s)/2)**2*(r-l)/2,*point((l+r+(r-l)*s)/2))
        for j in range(8) for l,r in [(R(j)/8,R(j+1)/8)] for s,w in g]
def clock(x,y):
    v=t=u=R(0)
    for w,a,b in fclock:
        f,j,k=val(x,y,a,b)
        v+=w*f**3
        t+=3*w*f*f*j
        u+=3*w*f*f*k
    h=(v+err).root(3)
    return h,(t+err)/(3*h*h),(u+err)/(3*h*h)
def model(x,y):
    assert x>=0 and y>=0 and x+y<R('.8')
    a=[val(x,y,*point(1+t)) for t in z]
    for i in nodes:
        m=integ(x,y,nodes[i])
        a[i]=m if i else dv(m,a[i])
    a.append(integ(x,y,future))
    a.append(clock(x,y))
    return tuple(zip(*a))
# Confirm actual witnesses with the full inverse covariance in ball arithmetic.
def witness(v):
    a,b,c=map(R,v)
    t=100/(a+b+c).sqrt()
    s=model(b/(a+b+c),c/(a+b+c))[0]
    r=[t*s[i]-Y[i] for i in I]
    score=r[0]**2/V[0][0]
    for i,j in pairs:
        u,v,w=V[i][i],V[i][j],V[j][j]
        score+=(w*r[i]**2-2*v*r[i]*r[j]+u*r[j]**2)/(u*w-v*v)
    assert score<budget
    print('Witness Q = %.5f +/- %.5f, light = %.6f +/- %.6f'%(float(score),float(score.rad())+1e-5,float(t*s[-2]),float((t*s[-2]).rad())+1e-6))
    print('Clock length %.5f +/- %.5f'%(float(t*s[-1]),float((t*s[-1]).rad())+1e-5))
    return t*s[-2]
assert witness(['9.417','2.608','.2457'])<R('31.52')
assert witness(['7.326','3.5815','0'])>R('35.05')
witness(['8.06','3.412','.0001'])

@lru_cache(None)
def at(x,y):
    return model(R(x),R(y))
W=np.linalg.inv(np.array(cov,float))
obs0=np.array([float(v) for v in Y])
def dot(w,v):return sum(a*b for a,b in zip(w,v))
def cell(i,j,n,metric,minimum,maximum):
    corners=[at((i+di)/n,(j+dj)/n) for di,dj in [(0,0),(1,0),(0,1),(1,1)]]
    corners=[tuple(col[:13]+(col[metric],) for col in item) for item in corners]
    v=corners[0][0]
    u=corners[3][0]
    lo=max(((Y[k]-rv[k])/v[k]).lower() for k in I)
    hi=min(((Y[k]+rv[k])/u[k]).upper() for k in I)
    if lo>hi:return True
    # Floating directions are proposals only. Every decision uses rigorous bounds.
    c=np.array([float((a+b)/2) for a,b in zip(v,u)])
    t=c[-1]
    vm=c[:13]
    wv=W@vm
    fit=wv@obs0/(wv@vm)
    def excluded(T,low):
        if (lo*v[-1]>T if low else hi*u[-1]<T):return True
        a=min(float(T)/t,fit) if low else max(float(T)/t,fit)
        w=[R(float(h)) for h in W@(obs0-a*vm)]
        b=dot(w,Y)-(budget*sum(w[i]*w[j]*q for i,j,q in terms)).sqrt()
        # Necessary w.v >= b/amplitude. The forbidden half gives a linear lower bound.
        if (low and b>0) or (not low and b<0):
            coeff=w+[-b/T]
            rhs=R(0)
        else:
            coeff=w+[R(0)]
            rhs=(b/hi if b>0 else b/lo) if not b.contains(0) else (b/lo).union(b/hi)
        # An upper bound from a convex secant for positive coefficients,
        # a tangent at the lower left for negative coefficients.
        for m,(f,_,_) in enumerate(corners):
            l,fx,fy=corners[0]
            high=R(0)
            for index,k in enumerate(coeff):
                if k>=0: high+=k*f[index]
                elif k<0: high+=k*(l[index]+((m%2)*fx[index]+(m//2)*fy[index])/n)
                else:return False
            if not high<rhs:return False
        return True
    return excluded(minimum,True) and excluded(maximum,False)
for metric,low,high,name in [(13,'31.50','35.07','light'),(14,'30.49','33.40','clock')]:
    queue=[(i,j,32) for i in range(24) for j in range(24) if i+j<24]
    total=finest=0
    while queue:
        i,j,n=queue.pop()
        if 4*(i+j)>=3*n:continue
        finest=max(finest,n)
        total+=1
        if not cell(i,j,n,metric,R(low),R(high)):
            assert n<2**20,(i,j,n)
            queue.extend((2*i+k,2*j+h,n*2) for k in range(2) for h in range(2))
    print('Boxes checked',total,'finest denominator',finest,'vertices cached',at.cache_info().currsize)
    print('All allowed models satisfy',low,'<',name,'length in ruler units <',high)
# Counterexample: replace the constant A by A*(1+epsilon)/(1+epsilon*a^3).
# For past scale factors a<=1, relative errors of readouts are at most epsilon/2.
e=R('0.000001')
s=model(R('3.412')/R('11.4721'),R('.0001')/R('11.4721'))[0]
p=[100*t/R('11.4721').sqrt() for t in s[:13]]
r=[p[i]-Y[i]+R(0,(p[i]*e/2).upper()) for i in I]
score=r[0]**2/V[0][0]
for i,j in pairs:
    u,v,w=V[i][i],V[i][j],V[j][j]
    score+=(w*r[i]**2-2*v*r[i]*r[j]+u*r[j]**2)/(u*w-v*v)
assert score<11
print('Alternative future with both integrals divergent: same 13 summaries fitted at Q < 11.')
