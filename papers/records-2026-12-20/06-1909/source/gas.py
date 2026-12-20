"""Deterministic equilibrium checks. No astronomical data are used."""
from math import exp,log,log1p,fsum
from fractions import Fraction as Q
from itertools import product
import csv


def box(d,k,b):
    # k energy shells. 6*t*t independent binary modes at energy t*d.
    # Only the two axial directions have nonzero longitudinal momentum.
    V=6/d**3
    modes=k*(k+1)*(2*k+1)
    rows=[]
    for t in range(1,k+1):
        e=t*d
        x=exp(-b*e)
        f=x/(1+x)
        w=f*(1-f)
        rows.append([d*e**2*z for z in (log1p(x),e*f,f,e*e*w,e*w,w,e*e*w/3)])
    phi,rho,n,A,B,C,P=[fsum(row) for row in zip(*rows)]
    H=rho+phi/b
    S=b*H
    ward=b*b*P
    cost=(C*H**2-2*B*H*n+A*n*n)/(A*C-B**2)
    thermal=n*n/C
    moving=H*H/P
    exact_bias=(B*H-A*n)**2/((A*C-B**2)*H**2)
    assert abs(3*cost/moving-1-exact_bias)<1e-10
    # exact finite-shell identity checked in floating point
    assert abs(cost-thermal-(C*H-B*n)**2/(C*(A*C-B**2)))<1.e-8*cost
    threshold=modes*log(2)/V-b*b*((k*d)**2/8+(2*k*d)**2/4)*modes/V
    # Sum the variance bounds of the individual independent bits,
    # using the worst one-bit ranges rather than the full-room ranges.
    assert S-ward>=threshold-1.e-9
    return dict(d=d,k=k,L=d*k,b=b,binary_modes=modes,phi=phi,rho=rho,n=n,
                target=S,actual=ward,boost_error=abs(ward/S-1),
                density_error=abs(3*cost/S-1),motion_error=abs(moving/S-1),
                heat_ratio=thermal/cost,ratio_error=exact_bias,
                entropy_fraction=S*V/(modes*log(2)),floor=threshold)


def projection():
    # Exact odds 1:2,1:4,1:8 at b=log(2). Binary occupation of 3 modes.
    # Add a hidden coin, then change its probabilities without changing charges.
    vals=[]
    for s,t,u,j in product(range(2),repeat=4):
        E=s+2*t+3*u
        N=s+t+u
        P=s-u
        vals.append((E,N,P,j,Q(1,2**E)*Q(1+j,3)))
    z=sum(row[-1] for row in vals)
    prob=[r[-1]/z for r in vals]
    score=[Q(e+2*n-p,5) for e,n,p,j,r in vals]
    avg=sum(p*v for p,v in zip(prob,score))
    g=[p*(l-avg) for p,l in zip(prob,score)]
    alt=[v+Q((-1)**i,100) for i,v in enumerate(g)]
    def size(w):return sum(x*x/p for x,p in zip(w,prob))
    def read(t):return [sum(t)]+[sum(y*r[j] for y,r in zip(t,vals)) for j in range(3)]
    assert read(g)==read(alt) and sum(g)==0
    assert size(alt)==size(g)+size([v-x for v,x in zip(g,alt)])
    assert size(alt)>size(g)
    print("Exact charge-constrained costs",size(g),size(alt))


if __name__=='__main__':
    if not __debug__:raise RuntimeError("Enable assertions")
    projection()
    out=[]
    for i in range(7):
        d=2.**(-i)
        k=(4+6*i)*2**i
        part=[box(d,k,b) for b in (.5,1.,2.)]
        out+=part
        err=[max(r[key] for r in part) for key in ('boost_error','density_error','motion_error','ratio_error')]
        print(i,k,part[0]['binary_modes'],"max errors",*[f'{v:.5g}' for v in err],"heat/adiabatic",round(part[1]['heat_ratio'],7))
    assert max(err)<1.e-4
    for b in (1.e-4,.001,.01,.05,.1,.25,.5,1.,2.,4.):
        out.append(box(.25,32,b))
    assert out[-10]["boost_error"]>.999 and out[-10]['floor']>0
    with open("gas.csv","w",newline="") as f:
        w=csv.DictWriter(f,list(out[0]))
        w.writeheader()
        w.writerows(out)
    print("PASS  Independent finite binary modes. Three temperatures per grid, plus fixed-grid sweep.")
