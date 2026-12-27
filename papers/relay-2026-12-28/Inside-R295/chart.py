"""Precompute return curves from the occupied energies and probabilities."""
import numpy as np
from math import pi,acos
from scipy.optimize import brentq
from returns import bound,state

def samples():
    minimax=brentq(lambda t:bound(t)+t,0,.1)
    heights=[]
    for j in range(101):
        t=j/1000
        heights.append([j,t*t,max(0.,-bound(t))**2,max(0.,.054983-1.28*t)])
    def lift(nodes,weights):
        a=np.array([2*acos(v) for v in nodes])
        return np.r_[a,-a],np.tile(weights,2)/2
    cases=[state(0),state(minimax),
           lift([-.108655108534155,.715814980222922,1],
           [.265215482966,.487923059401,.246861457633]),
           lift([0,.72161971255706,1,-.541589554337306],
           [.242985657771,.455194496988,.246836664048,.054983181194])]
    curves=[]
    for i,(k,w) in enumerate(cases):
        assert abs(sum(w)-1)<1e-11
        def prob(t):return abs(np.sum(w*np.exp(-1j*k*t)))**2
        if i>=2:assert max(prob(t) for t in (1,1.5,2,3))<1e-20
        curves.append([np.ptp(k)/pi,*[prob(j/100) for j in range(301)]])
    return dict(curves=curves,heights=heights)
