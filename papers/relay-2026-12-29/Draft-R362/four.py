"""Four independently set physical flip patterns. Test both feasible regions."""
from itertools import product
from math import sqrt,pi,sin,cos
import numpy as np

rng=np.random.default_rng(3620)
g=1/sqrt(2)
I=np.eye(2)
X=I[::-1]
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1.,-1.])
k=np.kron
bits=list(product(range(2),repeat=2))
axes=[[X,-Y],[(X+Y)*g,(X-Y)*g]]
bell=np.eye(4)
tau=[(bell[0]+sign*bell[3])*g for sign in [1,-1]]
plus,minus=(Z+X)*g


def check(x,y):
    assert np.max(abs(np.asarray(x)-np.asarray(y)))<2.e-10


def raw(psi,a,b):
    # Incoming axes qL, qR, carrier L, carrier R.
    p=psi.reshape(2,2,-1)
    q=[]
    for u,v in bits:
        value=0.
        for i,j in bits:
            x,y=i^u,j^v
            value+=(-1)**(x*y)*np.vdot(p[i,j],k(a[x],b[y])@p[i,j]).real
        q.append(value)
    d=1-np.vdot(p[0],p[1]).real-np.vdot(p[:,0],p[:,1]).real
    l=sum(q)/4
    r=(q[0]-q[1]-q[2]+q[3])/4
    assert l*l+r*r<=.5+1.e-10
    assert 2*r*r+(1-d)**2<=1+1.e-10
    return d,l,r,np.asarray(q)


def edge(angle):
    return cos(angle)*k(k(plus,plus),tau[0])-1j*sin(angle)*k(k(minus,minus),tau[1])


def extremes():
    # Boundary arcs, including the two signs and both sides of d=1.
    for t in np.linspace(-pi/2,pi/2,241):
        d,l,r,q=raw(edge(t),*axes)
        check([1-d,l,r],[cos(2*t),g*cos(2*t),g*sin(2*t)])
        check(q,[l+r,l-r,l-r,l+r])
    _,l,r,q=raw(edge(np.arctan(.2)),*axes)
    check([l,r],[12*g/13,5*g/13])
    print("241 pure boundary states. 5:1 design.")
    print("Wins for 00 01 10 11:",*(f"{w:.8f}" for w in (1+q)/2))
    print(f"Mean sign {l:.10f}, contrast {r:.10f}, classical maximum at that defect {25/338:.10f}.")
    # Every corner of each classical rectangle at 101 defects.
    one=np.ones((1,1))
    for d in np.linspace(0,2,101):
        t=.5*np.arcsin(1-d)
        x=np.array([cos(t),sin(t)])
        for lsign,rsign in product([-1,1],repeat=2):
            y=x if rsign==-lsign else x[::-1]
            measured=raw(k(x,y),[lsign*one]*2,[one]*2)
            check(measured[:3],[d,lsign*.5,rsign*d*(2-d)/2])
    print("404 classical corners checked, including both extremes of the defect.")


def vector(n):
    v=rng.normal(size=n)+1j*rng.normal(size=n)
    return v/np.linalg.norm(v)


def signs(n):
    def draw():
        u=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
        return (u*rng.choice([-1.,1.],size=n))@u.conj().T
    return draw(),draw()


def interior():
    for j in range(300):
        m,n=int(rng.integers(1,6)),int(rng.integers(1,6))
        a,b=signs(m),signs(n)
        raw(vector(4*m*n),a,b)
        p=k(vector(2*m),vector(2*n)).reshape(2,m,2,n).transpose(0,2,1,3)
        d,l,r,_=raw(p,a,b)
        assert abs(l)<=.5+1.e-10 and abs(r)<=d*(2-d)/2+1.e-10
        # Construct any target in a random strip of the disk by four boundary states.
        d=rng.uniform(0,2)
        r=rng.uniform(-1.,1.)*sqrt(d*(2-d)/2)
        t=np.arcsin(r/g)/2
        v=cos(2*t)
        l=rng.uniform(-1.,1.)*g*v
        mix=np.zeros(3)
        for h,j0 in product([-1,1],repeat=2):
            wt=(1+h*(1-d)/v)*(1+j0*l/(g*v))/4
            rate=raw(edge(j0*t),[j0*X,-j0*Y],axes[1])
            point=np.array(rate[:3])
            if h<0:
                # Z on both raw qubits reverses their two X means, not the scores.
                z=k(k(Z,Z),np.eye(4))
                changed=raw(z@edge(j0*t),[j0*X,-j0*Y],axes[1])
                check(changed[:3],[2-point[0],point[1],point[2]])
                point=np.array(changed[:3])
            mix+=wt*point
        check(mix,[d,l,r])
    print("300 unrestricted and 300 product inputs. 300 interior targets reconstructed.")


if __name__=='__main__':
    extremes()
    interior()
