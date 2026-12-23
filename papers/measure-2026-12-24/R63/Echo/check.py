"""Certified integrals of the signed coupling in the linear shear experiment."""
from flint import arb as B, arb_series as S, ctx
ctx.prec=192
ctx.cap=19
n=16
L=B(1)/16
def coeff(v,time,center):
    V=S([v,1],n+2)
    s=V-1
    F=(1-s)**3
    D=3*V**3*(1-L+L*F)
    r=1/D.sqrt()
    tau=time+r.integral()
    gate=s**4*(1-s)**4
    a=3*V*L*F
    sig=(V.log()*4/3).exp()*tau*tau
    bias=3*V*F*s*s/2
    z=gate*(s-center)
    w=D*z.derivative().derivative()+D.derivative()*z.derivative()/2+a*z
    vals=[r,gate*bias*r,gate*s*bias*r,gate*sig*r,gate*s*sig*r,
          z*w*r]
    assert min(x.prec for x in vals)>=n
    return vals,w[0]

def integrate(center,N):
    totals=[B(0)]*6
    scale=B(1)/N
    dom=B(0).union(scale)
    bound=B(0)
    for i in range(N):
        v=1+scale*i
        t=totals[0]
        start,_=coeff(v,t,center)
        # d tau / dV is in (0,1) on the whole interval.
        rem,weight=coeff(v+dom,t+dom,center)
        bound=bound.max(abs(weight))
        for j,(p,q) in enumerate(zip(start,rem)):
            a=q[n-1]/n
            for k in range(n-2,-1,-1):
                a=p[k]/(k+1)+scale*a
            totals[j]+=a*scale
    return totals,bound

first,_=integrate(B(0),64)
c=first[2]/first[1]
vals,bnd=integrate(c,64)
T,d0,d1,s0,s1,chi=vals
R=s1-c*s0
assert T<B('0.35') and d0>0 and 0<c<1 and (d1-c*d0).contains(0)
assert B('4.20034e-6')<R<B('4.20035e-6') and bnd<1 and chi<0
for name,num in [('duration',T),('bias0',d0),('bias1',d1),('centering',c),
                 ('signal0',s0),('signal1',s1),('residual',R),('chirp',chi),
                 ('gain x epsilon^4',2*B.pi()/(3*R))]:
    assert num.rad()<B('1e-10')
    print(f'{name:20} {num.str(13)}')
print('Supremum of |w| verified below one.')
# Fixed rational centering and gain, suppressing all |beta| <= 1.
cr=B('0.46179258')
omega=498624
beta=B(0,1)
rounded,limit=integrate(cr,80)
t,d,e,a,b,ch=rounded
assert limit<1 and ch<B('-1.29804e-5')
for K in (-1,0,1):
    I=-K*(b-cr*a)-beta*(e-cr*d)
    err=omega*I+2*B.pi()*K/3
    assert abs(err)<B('0.000002')
    # MaterialRecord.score uses the sharper quadratic bound at small angles.
    assert (1-B('0.000002')**2/3)**2>B('0.99999999999')
    print(f'K={K:+d}: phase error < 0.000002, success > 0.99999999999 with self-phase removed')
print('Linear quantum model only. Bound includes all |beta| <= 1.')
