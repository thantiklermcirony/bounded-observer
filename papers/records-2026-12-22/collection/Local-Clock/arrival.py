"""Reference wave curves in the massless comparison. See Test.md and bounds.py."""
import math
import numpy as np

def shape(n):
    # B=sin(2t)^10 on [0,pi/2], f = normalized B'', g=f'/10
    j=np.arange(-5,6,dtype=float)
    c=np.array([math.comb(10,5+int(k))*(-1)**int(k) for k in j])/1024
    w=4*j
    k=-w*w*c
    k*=math.sqrt(10/((math.pi/2)*np.dot(k,k)))
    lag=n[:,None]-w
    integral=np.sinc(lag/4)*np.exp(-1j*lag*math.pi/4)*math.pi/2
    F=integral@k
    return F,1j*n*F/10

def terms(m=400):
    n=np.arange(1,m+1,dtype=float)
    F,G=shape(n)
    a=F/np.sqrt(2*np.pi*n)
    b=G/np.sqrt(2*np.pi*n)
    assert abs(2*np.vdot(b,a).imag+1)<1.e-11
    assert abs(np.sum(abs(F)**2)/np.pi-10)<1.e-10
    assert abs(np.sum(abs(G)**2)/np.pi-6416/650)<1.e-10
    return n,np.tile(a,2)/math.sqrt(2),np.tile(b,2)/math.sqrt(2)
def witness(data,dt=0,dx=0):
    n,A,g=data
    phase=np.exp(-1j*np.r_[n*(dt-dx),n*(dt+dx)])
    B=g*phase
    C=2*A*phase
    chi=lambda v:math.exp(-np.vdot(v,v).real/2)
    angle=lambda v,w:2*np.vdot(w,v).imag
    h=chi(C-2*A)
    r=chi(C-2*A-B)
    s=chi(B)
    beta=angle(B,C)/2
    alpha=angle(A,B)
    w=(3-2*h-2*r*math.sin(beta)+2*s*math.sin(alpha))/18
    return w,alpha,h,r,s
def curve(data,dt,dx=0):
    w,alpha,h,r,s=witness(data,dt,dx)
    relay=math.exp(-np.vdot(data[2],data[2]).real/8)*math.sin(-math.pi*witness(data,0,dx)[1]/2)
    return [w,alpha,.5-relay*w/4]

if __name__=="__main__":
    data=terms()
    fine=terms(800)
    print("Vacuum variances massless reference  %.9f %.9f"%(np.vdot(data[1],data[1]).real,np.vdot(data[2],data[2]).real))
    print("delay offset   witness   commutator   final bit")
    for d in [-2.6,-1.8,-1.57,-1.,-.5,-.24,-.1,-.05,-.02,0.,.02,.05,.1,.24,.5,1.]:
        print("%6.2f"%d,*("%.9f"%v for v in curve(data,d)))
    for j in range(-300,151):
        row=curve(data,j/100)
        assert np.max(abs(np.array(row)-curve(fine,j/100)))<1.e-10
        if j<=-158:assert abs(row[1])<1e-10 and row[0]>=0
    print("451 arrival offsets agree to 1e-10 with doubled radial frequency range")
