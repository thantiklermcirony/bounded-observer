"""Infer anomalous work from measured left/right pulse positions.
Simulations and inference are kept separate. Inputs are local frozen
states, not different times along a single physical trajectory.
"""
import csv
import math
import numpy as np
import pulses as p


def infer(rows,n,U,g):
    # Uses only the speeds at path nodes and the state at the endpoint.
    return -n*(1+2*n)*U**2/g*sum(r['weight']*r['t']*(r['left']+r['right']) for r in rows)


def run(J,eta,n=.2,U=-.08,g=.9):
    original=p.N0,p.U0,p.GAMMA,p.LAPSE
    nodes,w=np.polynomial.legendre.leggauss(4)
    rows=[]
    try:
        for t,weight in zip((nodes+1)/2,w/2):
            p.U0=t*U
            p.GAMMA=math.sqrt(g*g-U*U+p.U0**2)
            p.N0=n*p.GAMMA/g
            p.LAPSE=1/(1+2*p.N0)
            p.check_derivative(eta)
            _,peak,err=p.pulses(J,eta)
            rows.append(dict(J=J,eta=eta,t=t,weight=weight,n=p.N0,U=p.U0,Gamma=p.GAMMA,
                             left=peak[0],right=peak[1],shape_error=err))
    finally:
        p.N0,p.U0,p.GAMMA,p.LAPSE=original
    value=infer(rows,n,U,g)
    exact=eta*n**2*U**3
    print(f"{J:4} eta={eta:g} predicted from peaks {value:+.11g} actual {exact:+.11g} "
          f"absolute gap {abs(value-exact):.7g} relative to pressure work {value/(-n*n*U):+.8f}",flush=True)
    if eta==0: assert abs(value)<1e-12
    return rows,abs(value-exact)


if __name__=='__main__':
    if not __debug__: raise RuntimeError("Enable assertions")
    rows=run(512,0.)[0]
    errors=[]
    for J in (512,1024,2048,4096):
        r,e=run(J,8.)
        rows+=r
        errors.append(e)
    assert all(u>v for u,v in zip(errors,errors[1:]))
    assert errors[-1]<1.e-7
    with open('path.csv','w',newline='') as f:
        w=csv.DictWriter(f,list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print('PASS  Four frozen experiments and peak positions. Same constitutive family.')
