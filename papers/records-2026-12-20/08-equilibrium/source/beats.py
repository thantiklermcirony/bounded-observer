"""Clock and Fisher check in the rest-energy models of collisions.py.
No clock-slowing formula used in the numerical generator. For a given
velocity solve the group velocity equation for the packet momentum.
"""
import numpy as np,csv
from collisions import C,state

def phase(v,m,d):
    y=np.linalg.solve(C,v)
    speed2=v@y
    lo=0.
    hi=16*m
    for _ in range(75):
        r=(lo+hi)/2
        _,vel,_=state(y*r,m,C,d)
        if vel@y<speed2:lo=r
        else:hi=r
    p=r*y
    H,w,_=state(p,m,C,d)
    assert np.linalg.norm(v-w)<1.e-12
    return H-p@v

def info(beta,m,d,n):
    # Radial variable z=|C^(1/2)p|, angle integrated exactly.
    a,b=np.polynomial.legendre.leggauss(n)
    z=(a+1)*40/beta
    H=np.sqrt(m*m+z*z)
    H=H+d*(H-m)**2/H
    w=b*z*z*np.exp(-beta*(H-m))
    w/=sum(w)
    return beta**2*(w@z**2)/3,1+beta*(w@H)

def run():
    rng=np.random.default_rng(2626)
    rows=[]
    for d in [0,.002,.2]:
        gaps=[]
        errors=[]
        for beta in [.5,1.,2.,5.]:
            vals=[]
            for m in [1.,1.4]:
                x,y=info(beta,m,d,128)
                a,b=info(beta,m,d,160)
                assert max(abs(x-a),abs(y-b))<2.e-10
                vals.append((x,y))
                errors.append(abs(x/y-1))
            for target in [.1,.35,.6,.85]:
                v=rng.normal(size=3)
                v*=target/np.sqrt(v@np.linalg.solve(C,v))
                f=(phase(v,1.4,d)-phase(v,1.,d))/.4
                reference=np.sqrt(1-target*target)
                gaps.append(abs(reference-f))
                rows.append([d,beta,target,*v,f,reference,*vals[0],*vals[1]])
        print("deformation",d,"peak phase error",max(gaps),"peak normalized Fisher error",max(errors))
        assert max(errors)<2e-10 and max(gaps)<2e-13 if not d else min(max(gaps),max(errors))>1e-5
    with open('beats.csv','w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['deformation','beta','speed','v1','v2','v3','beat_ratio','reference','F1','scale1','F2','scale2'])
        w.writerows(rows)
    print("PASS  Phase differences and thermal moments.")
if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    run()
