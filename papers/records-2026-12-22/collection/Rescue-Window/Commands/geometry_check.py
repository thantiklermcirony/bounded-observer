"""Check two-filter order, direct velocity arithmetic and examples. Standard Python."""
from math import cosh,sinh,atanh,acosh,pi,atan,sqrt,log,exp
from decimal import Decimal as Q,getcontext
def doppler():
    getcontext().prec=45
    # Table I of Botermann et al. arXiv:1409.7951, all four frequencies in MHz
    a,p,r1,r2=map(Q,['384225534.98','777210326.98','546455143.0','546474960.7'])
    raw=(a*p/(r1*r2)).sqrt()
    frac=sum((Q(e)/v)**2 for v,e in zip((a,p,r1,r2),('1.6','1.25','.43','.43'))).sqrt()/2
    print("Lithium relative closure ppb, tabulated inputs",(raw-1)*10**9)
    print("Independent-error propagation ppb",raw*frac*10**9)
    assert 1.4<float((raw-1)*10**9)<1.6
    print("No time dilation at nominal beta = .338, product-root residual",1/sqrt(1-.338**2)-1)
def verify():
    # A and B are traceless involutions at a chosen angle in a real 2x2 block.
    def mul(x,y):
        return tuple(sum(x[2*i+k]*y[2*k+j] for k in range(2)) for i in range(2) for j in range(2))
    def tr(x):return x[0]+x[3]
    def filt(A,s):
        q=(sqrt((1+s)/2)+sqrt((1-s)/2))/2
        r=(sqrt((1+s)/2)-sqrt((1-s)/2))/2
        return tuple(q*i+r*j for i,j in zip((1,0,0,1),A))
    def run(x,y,A,B):
        a,b=filt(A,x),filt(B,y)
        s=mul(b,mul(mul(a,a),b))
        return tr(s)/2,tr(mul(A,s))/2,tr(mul(B,s))/2
    for c in (0,.25,.6,.9,1):
        for u,v in ((.6,.8),(.8,.6),(.2,.99),(.7,1.),(-.31,.07)):
            sums=[0.]*3
            for sign in (-1,1):
                b=(1,0,0,-1)
                a=(sign*c,sqrt(1-c*c),sqrt(1-c*c),-sign*c)
                for i,k in enumerate(run(u,v,a,b)):sums[i]+=k/2
            prob,A,B=sums
            assert abs(prob-.25)<1e-12 and abs(B/prob-v)<1e-12
            assert abs(A/prob-u*(sqrt(1-v*v)+(1-sqrt(1-v*v))*c*c))<1e-12
            if u==.6 and v==.8:print("m=%.4f success %.4f AafterB %.6f B %.6f"%(c*c,prob,A/prob,B/prob))
    x,y=.6,.8
    r=sqrt((1-y*y)*x*x+y*y)
    d=atanh(r)
    k=lambda x:x/(1+sqrt(1-x*x))
    angle=2*atan(k(x)*k(y))
    print("r",r,"distance",d,"cosh",cosh(d),"rotation, degrees",angle*180/pi)
    assert abs(cosh(d)-cosh(atanh(x))*cosh(atanh(y)))<1e-13
    assert abs(angle-2*atan(1/6))<1e-13
def ticks():
    alpha,b=.51,.49
    lam=log((alpha+b)/(alpha-b))
    angle=atan(b/alpha)
    u=v=1.
    for n in range(4):
        print(n,"tick signed contrast",round((u+v)/2,9))
        if n<3: assert u+v>0
        else: assert u+v<0
        u,v=alpha*u-b*v,b*u+alpha*v
    print("continuous angular interpolation T",pi/(2*angle),"lambda",lam,"lambda*3",lam*3)
    assert pi/(2*angle)*lam>2*pi
if __name__=='__main__':
    doppler()
    verify()
    ticks()
