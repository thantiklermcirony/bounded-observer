"""Full backward triangle for a compact C4 ramp. Diagnostics, separate from the proof."""
import numpy as np
def run(q,N,v=6.0):
    h=1/N
    n2=N//4+2*(N//506)
    n1=n2-N//8
    assert N%16==0 and N%506==0
    w=1/256
    def sc(x):
        if q==0:return x,np.ones_like(x)
        if q==1:return np.sin(x),np.cos(x)
        z=np.sqrt(-q)
        return np.sinh(z*x)/z,np.cosh(z*x)
    def init(n):
        x=np.arange(-N//4-n2+n,-N//4+n2-n+1,2)*h
        z=np.clip(x/w,0,1)*np.pi
        theta=w*(z-2*np.sin(2*z)/3+np.sin(4*z)/12)/np.pi
        ux=8*np.sin(z)**4/3
        uxx=32*np.pi/(3*w)*np.sin(z)**3*np.cos(z)
        s,c=sc(.15)
        radius=.15+n*(v*h-.5*h*h*(v+s*c*ux**2))
        theta+=n*.5*h*h*uxx
        S,C=sc(radius)
        return np.array([C,S*np.cos(theta),S*np.sin(theta)])
    def dot(A,B):
        return A[0]*B[0]+q*(A[1]*B[1]+A[2]*B[2])
    south,row=init(0),init(1)
    for n in range(1,n2):
        rho=(N+n-.5)/(N+n+.5)
        L,R=row[:,:-1],row[:,1:]
        S=south[:,1:-1]
        M=(L+R)/2
        if q:
            Z=dot(M,M)
            C=dot(S,M)
            k=(np.sqrt((1-rho*rho)*Z+(rho*C)**2)+rho*C)/Z
        else:k=1+rho
        north=k*M-rho*S
        if n+1==n1:
            y1=np.arctan2(north[2,-1],north[1,-1])
        south,row=row,north
    assert row.shape==(3,1)
    y2=np.arctan2(row[2,0],row[1,0])
    return y1,y2,y2/y1
for q in (1,0,-1,-2):
    history=[run(q,n) for n in [4048,8096,16192]]
    print("q=%2d ratios 4048,8096,16192:"%q,*(round(float(x[2]),5) for x in history))
    assert abs(history[-1][2]-history[-2][2])<.002
    assert [.71,.52,.41,.33][1-q]<history[-1][2]<[.78,.60,.48,.40][1-q]
print("Sampled smooth launches at offset 1/253 passed.")
