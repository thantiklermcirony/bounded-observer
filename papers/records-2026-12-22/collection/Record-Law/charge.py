"""Charge.md and Experiment.md. Two independent routes in a flat test cell."""
import numpy as np
from fractions import Fraction as F
from math import comb
from scipy.integrate import quad
# One-dimensional x dependence per unit transverse label area.
# X = diag(1,(t-1)/2,(t-1)/2) has constant first row, hence div X = 0.
# At T'=0 the three rods have zero q, the transverse Laplacian in
# the linearization of scalar curvature acts on a varying test function.
def moment(k):
    return F(0) if k%2 else F(2,k+1)
def derivative(k,n):
    p=1
    for j in range(n):p*=k-j
    return p
def direct(alpha,slope,quadratic,second):
    # exact gamma*(A_xx-tr A) = 2-4 alpha*t, with gamma=1.
    tensor=[2-12*alpha,-4*alpha*slope,-4*alpha*quadratic]
    # first test uses ramp advance f and tilt derivative w.
    # second uses unit advance and tilt derivative f*w.
    profile=[F(1)] if second else [F(2),F(1)]
    weight=[F(0)]*10
    for j in range(5):
        v=(-1)**j*comb(4,j)
        weight[2*j]+=v*(2 if second else 1)
        if second:weight[2*j+1]+=v
    total=F(0)
    for i,c in enumerate(tensor):
        for j,d in enumerate(profile):
            for k,b in enumerate(weight):
                if j+k>=2:
                    total+=c*d*b*(derivative(j,2)-derivative(k,2))*moment(i+j+k-2)
    return total
m=sum((-1)**j*comb(4,j)*moment(2*j) for j in range(5))
assert m==F(256,315)
for alpha in [F(0),F(1,80),F(-1,80)]:
    for quadratic in [F(0),F(1,10)]:
        a,b=[direct(alpha,F(1,5),quadratic,i) for i in [False,True]]
        assert a/m==4*alpha*(F(2,5)+4*quadratic)
        assert b/m==4*alpha*4*quadratic
        assert (a-b)/(2*m)==4*alpha/5
        print('alpha %s, quadratic %s, normalized responses %s %s, readout %s'%(
            alpha,quadratic,a/m,b/m,(a-b)/(2*m)))
# At nonzero clock tilt, explicitly solve the clock and spatial constraints.
def single(x,eps,second,alpha=.0125):
    t=3+.2*x+.1*x*x
    w=(1-x*x)**4
    dw=-8*x*(1-x*x)**3
    f,df=2+x,1.
    if second:
        w,dw=f*w,df*w+f*dw
        f,df=1.,0.
    theta=eps*w
    root=np.sqrt(1+theta*theta)
    E=t-1-alpha*t*t
    q0=2*E/(root+np.sqrt(root*root+2*E*theta*theta))
    q1=-q0*theta
    assert abs(q0*root+q1*q1/2-E)<1e-12 and q0>0
    assert abs(q1+q0*theta)<1e-12
    rate=root-q1*theta
    assert abs(rate**2-1-(1+2*E)*theta**2)<1e-12
    # Integrate the divergence in (1) by parts. B^1=4 alpha t'.
    return (w*df-f*dw)*4*alpha*(.2+.2*x)/rate**2
def estimate(eps,alpha=.0125):
    tests=[quad(single,-1.,1.,args=(eps,second,alpha),epsabs=1e-13)[0] for second in [False,True]]
    return (tests[0]-tests[1])/(2*float(m))
factor=F(1,50)*(6+m)*F(28,5)*10/(2*m)
print('Upper coefficient on squared tilt %.8f'%float(factor))
for eps in [.1,.05,.02,.01,.005,.001]:
    val=estimate(eps)
    assert abs(val-.01)<factor*eps**2 and estimate(eps,0.)==0
    print('tilt %.3f, recovered %.9f, error %.9f'%(eps,val,abs(val-.01)))
