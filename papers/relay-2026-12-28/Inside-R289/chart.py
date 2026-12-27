from math import sin,cos,pi,sqrt,asin
from birth import budget
def samples():
    rows=[]
    for n in range(2,33):
        x=pi/(2*n)
        m=n//2
        r=sin(2*m*x)**2
        f,c=budget(n,m,r,24,12)
        rows.append([n,x*180/pi,cos(x)**2,r/2,f,c,sin(x/2)**2])
    data=[[max(0.5,cos(min(pi/4,n*asin(sqrt(j/100000))))**2) for j in range(101)] for n in range(2,33)]
    return dict(rows=rows,table=data)
