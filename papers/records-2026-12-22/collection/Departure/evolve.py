"""Linear Einstein and angular evolution in ruler units. Python, NumPy, SciPy and Numba."""
from pathlib import Path
from math import sqrt,exp,log,pi,ceil
import numpy as np
from scipy.integrate import solve_ivp
from numba import njit
RD=147.76460497
C=.00033987793462
A=.00080594
B=.02237*(RD/2997.92458)**2
C0=C-B
G=2.4729027417213614e-5*(RD/2997.92458)**2
R=G*(1+7/8*(4/11)**(4/3)*3.044)
N=R-G
W=1.e-7
SV=100.75851888
opacity=np.log(np.loadtxt(Path(__file__).with_name('opacity.txt')))
ZOBS=1.61
AS=exp(3.044)*1.e-10
NS=.9649

@njit
def interp(q,t):
    # local cubic interpolation on an equally spaced mesh
    f=max(0.,min(7500.,500*t))
    i=min(7498,max(1,int(f)))
    x=f-i
    return exp((-q[i-1]*x*(x-1)*(x-2)+3*q[i]*(x+1)*(x-1)*(x-2)
      -3*q[i+1]*(x+1)*x*(x-2)+q[i+2]*(x+1)*x*(x-1))/6)
def matrix(b,w,n):
    j=np.arange(n+2,dtype=float)
    k=np.sqrt(np.maximum(0.,(b*b+w*(1-j*j))/(4*j*j-1)))
    return j*k,np.sqrt(np.maximum(0.,j*j-4))*k
@njit
def rhs(x,s,b,w,d,e,op,absorb):
    # x=ln(a/a_today), Hc is conformal in ruler units.
    y=exp(-x)
    H=sqrt(A/y**2+C*y+R*y*y)
    tau=interp(op,-x)
    P,dc,vc,db,vb,r,rp=s[:7]
    n=len(d)-2
    g=7
    m=g+n+1
    pol=m+n+1
    h=np.empty_like(s)
    piA=1.6*y*y*(G*s[g+2]+N*s[m+2])/(d[1]*d[2])
    F=P-(1.-3.*w/(b*b))*piA
    vG=sqrt(3.)*s[g+1]
    vN=sqrt(3.)*s[m+1]
    mom=1.5*y*(C0*vc+B*vb)+2.*y*y*(G*vG+N*vN)
    dp=mom/b-H*F
    h[0]=dp
    h[1]=-b*vc+3.*dp
    h[2]=-H*vc+b*F
    h[3]=-b*vb+3.*dp
    h[4]=-H*vb+b*F+(4.*G*y/(3.*B))*tau*(vG-vb)
    h[5]=rp
    h[6]=-2.*H*rp-b*b*r-w*piA
    for i in (g,m):
        h[i]=dp-d[1]*s[i+1]
        h[i+1]=d[1]*(s[i]+F)-d[2]*s[i+2]
    h[g+1]+=tau*(vb/sqrt(3.)-s[g+1])
    h[pol]=0.
    h[pol+1]=0.
    for j in range(2,n):
        h[g+j]=d[j]*s[g+j-1]-d[j+1]*s[g+j+1]-tau*s[g+j]
        h[m+j]=d[j]*s[m+j-1]-d[j+1]*s[m+j+1]
        h[pol+j]=e[j]*s[pol+j-1]-e[j+1]*s[pol+j+1]-tau*s[pol+j]
    h[g+n]=d[n]*s[g+n-1]-tau*s[g+n]
    h[m+n]=d[n]*s[m+n-1]
    h[pol+n]=e[n]*s[pol+n-1]-tau*s[pol+n]
    pi2=(s[g+2]-sqrt(6.)*s[pol+2])*.1
    drive=3.*d[1]*d[2]/(b*b)*rp
    h[g+2]+=tau*pi2+drive
    h[m+2]+=drive
    h[pol+2]-=sqrt(6.)*tau*pi2
    if absorb:
        for j in range(n//2+1,n+1):
            ab=b*(2.*j/n-1)**3
            h[g+j]-=ab*s[g+j]
            h[m+j]-=ab*s[m+j]
            h[pol+j]-=ab*s[pol+j]
    return h/H

def seed(y,b,n):
    s=np.zeros(7+3*(n+1))
    J=3*C*y+4*R*y*y
    m=2*b*b/(2*b*b+3*J)
    s[0]=m-1
    s[1]=s[3]=3*m
    s[7]=s[8+n]=m
    return s
def check(y,b,n,s):
    H=sqrt(A/y**2+C*y+R*y*y)
    P,dc,vc,db,vb=s[:5]
    vG,vN=sqrt(3.)*s[8],sqrt(3.)*s[9+n]
    mom=1.5*y*(C0*vc+B*vb)+2*y*y*(G*vG+N*vN)
    source=1.5*y*(C0*dc+B*db)+6*y*y*(G*s[7]+N*s[8+n])
    com=(C0*dc+B*db+3*H*(C0*vc+B*vb)/b)/C
    return np.array([P,com,-b*vc/H,-b*vb/H,(b*b*P+source+3*H*mom/b)/(b*b+H*H),s[7],s[8],s[5]])
def solve(b,start=10600.,w=W,n=18,rtol=2e-8,end=ZOBS):
    d,e=matrix(b,w,n)
    state=seed(start,b,n)
    args=b,w,d,e,opacity,True
    for a,f,method in [(start,1500.,'LSODA'),(1500.,end,'DOP853')]:
        sol=solve_ivp(rhs,(-log(a),-log(f)),state,method=method,args=args,rtol=rtol,atol=rtol*1e-3)
        assert sol.success
        state=sol.y[:,-1]
    return check(end,b,n,state)
def power(t,k):
    # P in fiducial volume units
    density,v,vb=t[1:4]
    base=2*pi**2/k**3*AS*(k*SV/RD/.05)**(NS-1)
    return base*np.array([density**2,v**2,density*v,vb**2])
