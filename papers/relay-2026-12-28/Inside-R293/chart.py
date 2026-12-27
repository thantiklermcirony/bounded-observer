"""Offline tables for four independent calculations."""
from math import sin,cos,pi,asin
from robust import required

def samples():
    angle=[]
    for j in range(181):
        a=pi*j/180
        angle.append([j,sin(a),(41+40*cos(a))/81,3+j/720])
    rates=[]
    for m in range(2,13,2):
        for k in range(1,m+1):
            rates.append([m,k,0 if k==m else 2 if k*2<=m else 4,
                          0 if k==m else 2 if k*4<m*3 else 4])
    labels=[[j,4**j,6*4**(j-1),2*4**j-2**j,6**j] for j in range(1,9)]
    cost=[]
    for j in range(31):
        t=required(.8,.4,j/100)
        cost.append([j,t,3+asin(t)/(2*pi)])
    return dict(angle=angle,rates=rates,labels=labels,cost=cost)
