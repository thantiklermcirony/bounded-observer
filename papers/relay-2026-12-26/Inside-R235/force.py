"""Qubit checks for Force.md. Exact piecewise-constant unitary steps. Floats for tests."""
from math import sin,cos,acos,pi,sqrt,fsum
if not __debug__:
    raise RuntimeError("Run with assertions")

def dot(a,b):return sum(x.conjugate()*y for x,y in zip(a,b))
def length(a):return sqrt(dot(a,a).real)
def plus(a,b):return tuple(x+y for x,y in zip(a,b))
def scale(c,v):return tuple(c*x for x in v)
def apply(g,p):
    x,y,z=g
    a,b=p
    return z*a+(x-1j*y)*b,(x+1j*y)*a-z*b
def step(p,g,dt):
    l=length(g)
    return plus(scale(cos(l*dt),p),scale(-1j*sin(l*dt)/l if l else 0j,apply(g,p)))
def angle(p,q):
    assert abs(length(p)-1)<1e-11 and abs(length(q)-1)<1e-11
    return acos(min(1.,abs(dot(p,q))))
def std(p,a):
    v=apply(a,p)
    return length(plus(v,scale(-dot(p,v),p)))
init=(1/sqrt(2),1/sqrt(2))
def tests():
    # Equal superposition with opposite Z shifts, calibrated to target angle.
    for k in range(1,101):
        target=k*pi/200
        a,b=init,init
        for t in range(10):
            g=(0.,0.,target*(t+1)/110)
            a,b=step(a,g,1.),step(b,g,-1.)
        assert abs(angle(a,b)-target)<2e-12
    print("100 commuting qubit trials saturate the angular bound up to pi/2")
    # Same noncommuting drive in each history and opposite conditional term.
    # The integrated standard deviation on each constant segment is upper
    # bounded by left value + Lipschitz correction from the state displacement.
    for j in range(1,81):
        a,b,p=init,init,init
        bound=0.
        for t in range(32):
            g=(sin(j+t),cos(j*t),.3)
            d=scale(.012*j,(.2,cos(t),sin(j*t+.4)))
            dt=1/32
            # std(p,D)=min_c ||(D-c)p||. Use c from the segment start.
            bound+=dt*std(p,d)+dt**2*length(g)*length(d)
            a=step(a,plus(g,scale(.5,d)),dt)
            b=step(b,plus(g,scale(-.5,d)),dt)
            p=step(p,g,dt)
        assert angle(a,b)<=bound+1e-11
    print("80 noncommuting drive sequences within midpoint bounds")
    # Nonlinear, amplitude-only commuting coupling along the quarter circle.
    for N in [8,16,32,64]:
        y=1/(2*N)
        strength=pi/(12*y**3)
        def h(th):return strength*y**3*(cos(th)**3-sin(th)**3)
        def deriv(th):
            return -3*strength*y**3*cos(th)*sin(th)*(cos(th)+sin(th))
        M=2048
        sep=angle(step(init,(0,0,h(0)),1),step(init,(0,0,h(pi/2)),1))
        path=fsum(abs(deriv((k+.5)*pi/(2*M))) for k in range(M))*pi/(2*M)
        assert abs(path-sep)<1e-6 and abs(sep-pi/6)<1e-12
        assert abs(deriv(pi/4))/y>=2*N/3
    print("4 nonlinear amplitude paths checked, success 3/4")
if __name__=="__main__":tests()
