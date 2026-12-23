"""First quantum failure coefficient. Rigorous moments, not a finite-h error bound."""
from contextlib import redirect_stdout
from pathlib import Path
from io import StringIO
import runpy
from flint import arb as R, arb_series as S, ctx
with redirect_stdout(StringIO()):
    cy=runpy.run_path(str(Path(__file__).resolve().parents[1]/"Cycle"/"check.py"))
a,c,t,gamma,delta=[cy[k] for k in ('a','c','theta','eta','gap')]
ell=[a+t,-t,-a]
n=16
ctx.cap=n+5

def jets(v,init,profile):
    c,ell,length,power,eta=profile
    V=S([v,1],n+4)
    s=V-1
    F=(1-s)**3
    D=V*((15+F)/16+eta*s*s)
    rate=V*(3*D).sqrt()
    rho=1/rate
    A0=3*V*(F/16+eta)
    z=length*s**4*(1-s)**power*(s-c)
    vdot=rate*z.derivative()
    acc=rate*vdot.derivative()
    B=1-vdot*vdot/(2*D)
    A=vdot*acc/(2*D)
    assert B[0]>0
    b0=B.sqrt()
    m=rate*b0.derivative()/b0-A
    tau=init[0]+rho.integral()
    ret=[rho]
    cross=[]
    for i in (1,3):
        q=S([init[i]],n)
        p=S([init[i+1]],n)
        for j in range(1,n):
            q[j]=(rho*p)[j-1]/j
            p[j]=(-rho*A0*q)[j-1]/j
        ret.extend([rho*p,-rho*A0*q])
        cross.append(rho*(vdot*(p+m*q)/b0-acc*b0*q)/(2*D))
    ret.extend(cross)
    for e in ell:
        X=((V.log()*4/3)-(2*e/length)*z).exp()
        ret.extend([rho*X*tau,rho*X*tau*tau])
    assert len(ret)==13 and min(poly.prec for poly in ret)>=n
    return ret
def integrate(N,profile):
    y=list(map(R,[0,1,0,0,1]+[0]*8))
    step=R(1)/N
    cover=R(0).union(step)
    for i in range(N):
        v=1+step*i
        # tau, oscillator positions and velocities give the only dynamical inputs.
        big=[x+R(0,4*step) for x in y]
        base=jets(v,y,profile)
        box=jets(v+cover,big,profile)
        for j in range(5):
            assert big[j].contains_interior(y[j]+cover*box[j][0])
        for j,(f,b) in enumerate(zip(base,box)):
            term=b[n-1]/n
            for k in reversed(range(n-1)):
                term=f[k]/(k+1)+step*term
            y[j]+=step*term
    return y
def report(c,ell,gamma,delta,power,eta):
    length=sum(x*x for x in ell).sqrt()
    data=integrate(96,(c,ell,length,power,eta))
    T,q,p,r,s,C,D=data[:7]
    assert (q*s-p*r).contains(1)
    first=data[7::2]
    second=data[8::2]
    def variance(xs):
        mu=sum(xs)/3
        return sum((x-mu)*(x-mu) for x in xs)/3
    for j,b in zip([-1,0,1],second):
        assert (b-sum(second)/3-2*j*delta).contains(0)
    even=(C*C+D*D)/4
    odd=(variance(first)+variance(second))/(2*gamma)
    floor=16*R.pi()**2*gamma/27
    for label,value in [('cross q',C),('cross p',D),('flat error coefficient',even),
                        ('odd contribution',odd),('curved error coefficient',even+odd),
                        ('curved lower bound',floor)]:
        print(label,value.str(11))
    assert even>0 and odd>floor
    assert (even+odd)/gamma > 16*R.pi()**2/27
    print('Volume coefficient times curved error coefficient',((even+odd)/gamma).str(11))
    print('Symplectic identity and three moment identities enclosed.')
    print('Asymptotic coefficients only. Finite-epsilon remainder constants not evaluated.')
    return gamma,even+odd

print('Original homogeneous design')
g1,e1=report(c,ell,gamma,delta,4,R(0))
print('Recalibrated sixth-order design with permanent stiffness 1/256')
with redirect_stdout(StringIO()):
    su=runpy.run_path(str(Path(__file__).resolve().parents[1]/"Sound"/"check.py"))
    revised=su["moments"](6,R(1)/256)
ctx.cap=n+5
g2,e2=report(*revised,6,R(1)/256)
assert 834<g1/g2<835 and 927<e1/e2<928
print('Revised / original volume coefficient',(g1/g2).str(10))
print('Original / revised curved error coefficient',(e1/e2).str(10))
