"""R235 exact-form checks. Complex numbers represent real transverse pairs."""
from cmath import exp
from math import cos, sin, tan, sqrt, pi, log, fsum

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def dot(x,y):
    return (x.conjugate()*y).real


class Segment:
    def __init__(self,n,c,j):
        self.n=n
        self.c=c
        self.delta=d=c/n
        self.r=r=sqrt(1+d*d)
        self.alpha=sqrt((r+1)/2)
        self.beta=d/(2*self.alpha)
        self.length=l=pi/(2*n)
        self.s=j*l
        self.t=(j+1)*l
        self.a=cos(self.s)
        self.h=self.a/cos(self.t)
        self.phase=1 if j%2==0 else -1
        self.P=exp(-1j*n*d*d*l/(r+1))
        self.I=sin(l)/(self.a*cos(self.t))
        self.axis=1 if j%2==0 else 1j

    def q(self,x):
        return self.phase*exp(2j*self.n*x)

    def invS(self,x,z):
        return self.alpha*z-self.beta*self.q(x)*z.conjugate()

    def S(self,x,z):
        return self.alpha*z+self.beta*self.q(x)*z.conjugate()

    def invH(self,x,z):
        return (self.r*z-self.delta*self.q(x)*z.conjugate())/cos(self.s+x)**2

    def dH(self,x,z):
        a=cos(self.s+x)
        w=self.q(x)*z.conjugate()
        return -sin(2*(self.s+x))*(self.r*z+self.delta*w)+2j*self.c*a*a*w

    def common(self,m=128):
        # Composite Simpson in local phase. m even.
        assert m%2==0
        z=sum((1 if i in (0,m) else 2 if i%2==0 else 4)*
              exp(1j*pi*i/m)/cos(self.s+self.length*i/m)**2
              for i in range(m+1))*self.length/(3*m*self.I)
        d=self.delta
        rhs=d*(self.r/(self.r+1)-abs(z)**2)
        lo,hi=-pi/12,pi/12
        assert abs(z.real)<1/16 and z.imag>1/2
        for _ in range(56):
            mid=(lo+hi)/2
            if z.real*cos(2*mid)+z.imag*sin(2*mid)<rhs:
                lo=mid
            else:
                hi=mid
        p=exp(1j*mid)
        q=(self.r*p+d*z*p.conjugate())/(self.r**2-d*d*abs(z)**2)
        assert abs(dot(p,q)-1)<2e-14
        return self.axis*p,self.axis*q

    def check_join(self,w,q):
        # Re-integrate displacement and null duration at higher resolution.
        m=512
        dx=0j
        dv=0.
        p=self.a*q
        for i in range(m+1):
            x=self.length*i/m
            weight=(1 if i in (0,m) else 2 if i%2==0 else 4)*self.length/(3*m)
            vel=self.invH(x,p)
            dx+=weight*vel
            dv+=weight*dot(p,vel)/2
        assert abs(dx/self.I-self.a*w)<3e-9
        assert abs(dv/self.I-self.a**2/2)<3e-9

    def step(self,w,q):
        ini=self.invS(0,q)
        end=self.h*self.invS(self.length,q)
        b=end-self.P*ini
        b0=(self.h-1)*w
        D=(2+abs(end)**2)/(2+abs(ini)**2)
        D0=(2+self.h**2*abs(w)**2)/(2+abs(w)**2)
        assert abs(log(D/D0))<=6*self.delta+1e-13
        return b,b0,D/D0

    def integrate(self,q,B,W,Z,steps=512):
        # Coordinate parallel transport; x below is elapsed u.
        p=self.a*q
        y=self.invS(0,Z)/self.a
        def rhs(x,y):
            v=self.invH(x,p)
            return (-self.invH(x,self.dH(x,y+B*v))/2,
                    -dot(v,self.dH(x,y))/2)
        h=self.length/steps
        for i in range(steps):
            x=i*h
            k1,l1=rhs(x,y)
            k2,l2=rhs(x+h/2,y+h*k1/2)
            k3,l3=rhs(x+h/2,y+h*k2/2)
            k4,l4=rhs(x+h,y+h*k3)
            W+=h*(l1+2*l2+2*l3+l4)/6
            y+=h*(k1+2*k2+2*k3+k4)/6
        return W,cos(self.t)*self.S(self.length,y)

    def check_map(self,w,q):
        b,b0,_=self.step(w,q)
        V=self.I*self.a**2*dot(w,q)/2
        assert abs(b-b0)<=25*self.c*sqrt(18*V/self.n)
        for B,W,Z in [(1.,0.,0j),(0.,1.,0j),(0.,0.,1.),(0.,0.,1j),(.2,-3.,1+2j)]:
            W1,Z1=self.integrate(q,B,W,Z)
            assert abs(Z1-(self.P*Z+B*b))<1e-9
            assert abs(W1-(W+dot(b,self.P*Z)+B*abs(b)**2/2))<1e-9
            assert abs(2*B*W1-abs(Z1)**2-(2*B*W-abs(Z)**2))<2e-9


def main():
    print("N c  final frequency ratio  x,y chain offset  sqrt(N) first near-parallel offset")
    checks=0
    for n in [64,128,256,512,1024,2048]:
        for c in [.25,1.]:
            net=net0=0j
            logs=[]
            dv=0.
            for j in range(n//2):
                seg=Segment(n,c,j)
                w,q=seg.common()
                if j in (0,1,n//2-1):
                    seg.check_join(w,q)
                    seg.check_map(w,q)
                    checks+=5
                if j==0:
                    seg.check_map(sqrt(n)*w,sqrt(n)*q)
                    checks+=5
                    b,b0,_=seg.step(sqrt(n)*w,sqrt(n)*q)
                    near=sqrt(n)*abs(b-b0)
                    assert abs(near-c)<5/n
                    assert abs(n*seg.I/2-pi/4)<10/n**2
                b,b0,ratio=seg.step(w,q)
                assert ratio>=1+c/(2*n)
                logs.append(log(ratio))
                dv+=seg.I*seg.a**2/2
                net=seg.P*net+b
                net0+=b0
            assert dv<=.5
            assert fsum(logs)>=log(1+c/4)
            assert abs(fsum(logs)-c/3)<2/n
            assert abs(net-net0-(1+1j)*c/4)<5/n
            print(f"{n:4} {c:4.2f} {exp(fsum(logs)).real:.7f} "
                  f"{(net-net0).real:.6f} {(net-net0).imag:.6f} {near:.6f}")
    print("Coordinate RK4 comparisons",checks)
    print("Predicted limits at c=1: exp(1/3), 1/4, 1/4 and 1.")
    print("Quadrature and transport checks passed.")


if __name__=="__main__":
    main()
