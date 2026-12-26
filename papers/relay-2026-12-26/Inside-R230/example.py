"""Timelike geodesics and the metric response of R^2. Standard library only."""
from math import cos, sin, exp, sqrt, tau as circle, fsum


def gate(t):
    """Value and derivative of a smooth step on [1/8,7/8]."""
    if t<=0.125:return 0.,0.
    if t>=0.875:return 1.,0.
    z=(t-0.125)/0.75
    u,v=1/z,1/(1-z)
    k=exp(-abs(u-v))
    h=(k if u>v else 1.)/(1.+k)
    return h,k*(u*u+v*v)/(0.75*(1.+k)**2)


def experiment(L,count,steps,a=1.,b=-1.,smooth=False):
    # n=L^4. Variables d=L(nx-phi), p=L^5 dx/dtau, D=L^9(t-tau).
    r=1./L
    r5,r9,r10=r**5,r**9,r**10
    n=L**4
    delta=b*r**14
    def energy(c,s,w2):
        # On the static plateau. Includes the longitudinal velocity term.
        f=1+delta*c
        R=-delta*n**2*(c+delta*(1+c*c)*0.5)/(f*f)
        Rx=(1-delta**2)*delta*n**3*s/f**3
        Rxx=(1-delta**2)*delta*n**4*(c/f**3+3*delta*s*s/f**4)
        nx_over_n=-0.5*delta*n*s/f
        return 0.5*R*R-2*Rxx+2*w2*(nx_over_n*Rx-Rxx),R
    def path(phi):
        def rhs(tau,d,p,D,read):
            t=tau+r9*D
            arg=phi+r*d
            s,c=sin(arg),cos(arg)
            chi=gate(t)[1]
            rho=gate(2*t-2)[0]*gate(8-2*t)[0]
            A=2*a*chi+b*r5*rho
            f=1+r9*A*c
            w2=r10*p*p
            z=sqrt(f)
            dt=(r*p*p-A*c)/(z*(sqrt(1+w2)+z))
            dp=0.5*A*s*(1+w2)/f
            if read:
                assert chi==0 and rho==1 and 1.99<t<3.01
            value=energy(c,s,w2)[0] if read else 0.
            if smooth and read:
                value*=gate(tau-2.)[1]
            return p,dp,dt,value
        h=1./steps
        d=p=D=0.
        values=[]
        for j in range(3*steps):
            t=j*h
            read=j>=2*steps
            x,y,z,u=rhs(t,d,p,D,read)
            X,Y,Z,v=rhs(t+0.5*h,d+0.5*h*x,p+0.5*h*y,D+0.5*h*z,read)
            i,k,l,w=rhs(t+0.5*h,d+0.5*h*X,p+0.5*h*Y,D+0.5*h*Z,read)
            I,K,H,q=rhs(t+h,d+h*i,p+h*k,D+h*l,read)
            d+=h*(x+2*X+2*i+I)/6
            p+=h*(y+2*Y+2*k+K)/6
            D+=h*(z+2*Z+2*l+H)/6
            if read:values.append(h*(u+2*v+2*w+q)/6)
        return fsum(values)
    phases=[circle*j/count for j in range(count)]
    material=fsum(map(path,phases))/count
    # Use both exact integration-by-parts identities. Directly averaging
    # E at rest would lose the O(n^-3) mean by floating-point cancellation.
    rest=[]
    for phi in phases:
        c=cos(phi)
        R=energy(c,sin(phi),0.)[1]
        rest.append((sqrt(1+delta*c),0.5*R*R))
    spatial=fsum(u for z,u in rest)/count
    volume=-fsum(z*u for z,u in rest)/fsum(z for z,u in rest)
    return material,spatial,volume


if __name__=="__main__":
    print("a=1 b=-1, proper times 2 to 3, geodesics initially at rest")
    print("n, material, material/n^(1/4), slice*n^3, volume*n^3")
    for L in (4,8,16,32,64,128,256):
        n=L**4
        coarse=experiment(L,24,128)
        full=experiment(L,48,256)
        m,s,v=full
        assert abs(m-coarse[0])/L<1e-7
        assert abs(s*n**3-0.25)<1e-12 and abs(v*n**3+0.25)<1e-12
        assert m<0 and abs(m/L+2)<4/L**2
        print(n,*(format(x,'.7f') for x in (m,m/L,s*n**3,v*n**3)))
    assert abs(m/L+2)<1e-4
    print("24 x 128 vs 48 x 256: normalized material change < 1e-7")
    rev=experiment(16,24,128,b=1.)[0]/16
    off=experiment(16,24,128,a=0.)[0]/16
    assert rev>1.98 and abs(off)<1e-5
    print("n=65536, normalized material with b=1:",format(rev,'.7f'))
    print("n=65536, normalized material with a=0:",format(off,'.9f'))
    print("Smooth gate, odd n: n, four fixed labels / L, 48-phase quadrature / L")
    for L in (5,17,65,257):
        assert (L**4)%4==1
        fixed=experiment(L,4,256,smooth=True)[0]/L
        integral=experiment(L,48,256,smooth=True)[0]/L
        assert abs(fixed+2)<3/L**2 and abs(integral+2)<3/L**2
        print(L**4,format(fixed,'.7f'),format(integral,'.7f'))
