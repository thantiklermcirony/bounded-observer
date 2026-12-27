"""Displayed values computed independently of the page, including the
probability of first crossing by each sample horizon on the idealised law.
"""
from dynamics import guess
from gram import gap
from watch import stopping
from cap import limits
from math import pi,sqrt
def samples():
    cols=[]
    for j in range(101):
        v=j/100
        cols.append([v,guess(v),(max(0.,sqrt(1+2*v)-2*sqrt(1-v)))**2/9,(1+2*v)/16,gap(v,v,v)])
    return {'markers':cols,
            'arms':[[*limits(3,2,i*pi/180),*limits(3,3,i*pi/180)] for i in range(91)],
            'runs':[stopping(k/2,1-.75*k,200).tolist() for k in [1.,.95,.9,.8]]}
