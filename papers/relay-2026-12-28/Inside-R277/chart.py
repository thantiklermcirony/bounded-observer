"""Regenerate display values from the analytic fork and explicit rotation."""
import numpy as np
from least import least,untuned,shots
from calibrate import rotor,unit,norm
def samples():
    qs=[0,1e-5,1e-4,.001,.01,.05,.1,.2,.5,1.]
    forks=[]
    for q in qs:
        rows=[]
        for t in (.1,.2,.3,.4,.5,.6,.7,.8,.9):
            p=least(q,t)
            rows.append([q,(1+t)/2,untuned(q,t),p,shots(p) or 0])
        forks.append(rows)
    turn=[]
    n=8192
    theta=np.pi/(2*n)
    U=rotor(theta)[0][0]
    for k in range(0,n+1,64):
        x=np.linalg.matrix_power(U,k)@unit(2)
        turn.append([k,float(abs(x[1])**2),float(norm((U-np.eye(2))@unit(2))**2/10)])
    return dict(forks=forks,turn=turn)
