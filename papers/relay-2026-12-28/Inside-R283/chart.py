"""Offline display data. Each contact is one output."""
from walk import best
from pure import certify
from range import advance,survival,plan

def samples():
    paths=[]
    values=[]
    for D in range(11):
        u=[1]*(D+1)
        s=survival(D,1)
        row=[]
        for t in range(321):
            row.append([max(u)/4**t,float(1-next(s))])
            u=advance(u,1)
        paths.append(row)
        c,p,q,_=best(D+3,1)
        values.append([float(c),float(1/c),plan(D,1)[0],(D+1)*(D+2)])
    reference=[]
    for L in [3,5,8,9,11,15,21,31,41]:
        for n in range(1,(L+1)//2):
            c,p,q,h=best(L,n)
            low,high,_=certify(L,n)
            reference.append([L,n,float(c),float((low+high)/2)]+[float(t) for t in p+q]+[0.]*(82-2*L))
    return dict(walk=paths,values=values,reference=reference)
