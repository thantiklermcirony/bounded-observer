"""Exact population family used by the display, compared with matrix tests."""
from edge import *
def samples():
    phi=np.array([1.,0,0,1])/sqrt(2)
    e=np.array([0.,1,0,0])
    rows=[]
    for j in range(101):
        t=j/100
        T=np.column_stack([sqrt(t)*phi,sqrt(1-t)*e])
        q=half_concurrence(T)
        h=neg(T@dag(T))
        close(q,t/2)
        close(h,(sqrt(t*t+(1-t)**2)-(1-t))/2)
        rows.append([j,q,h])
    return {'rows':rows}
