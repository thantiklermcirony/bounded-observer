"""Build the offline chart. No network access."""
from math import asin,sin,cos,pi,sqrt
from boundary import target
from fresh import fresh
from echo import setting

def samples():
    t=1/sqrt(2+2*cos(pi/6))
    rows=[]
    for n in range(1,316):
        rho,k,phi,alpha,*_=setting(t,.01,n)
        rows.append([n,fresh(n),.5+.5*sin(n*phi/2),alpha])
    noise=[]
    for i in range(101):
        p=i/1.e7
        noise.append([i/10.,target(pi/630,asin(sqrt(p)),315)])
    return dict(rows=rows,noise=noise,edge=[1.e6*sin(pi/1260)**2])
