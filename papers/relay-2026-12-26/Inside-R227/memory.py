"""A gravitating recorder. Exact algebra checks and a rotation integrator.
All values are model units. No empirical data or external files required.
"""
from math import sqrt, sin, cos, pi
from fractions import Fraction as Q

g, nu, mass, bias, shift = .25, .0005, 1.5, 5.5, .25

def proof():
    # Constants used in Write.md. Use rational upper bounds, including pi<22/7.
    assert Q(41,10)**2 > 16+Q(1,16)
    assert Q(43,10)**2 > Q(17,4)**2+Q(1,16)
    assert Q(11,2)-Q(3,8) > Q(43,10)
    vmax=Q(1,2000)*Q(9,2)
    dmax=Q(1,2000)*Q(5,4)  # E >= 1
    gap=Q(1,4)
    r=vmax/(4*gap**2)+dmax/(4*gap)
    amplitude=gap/6+gap/12+(2+Q(11,7))*r
    assert amplitude**2 < Q(1,100)
    print("Uniform analytic upper bound on wrong bit:",amplitude**2,
          "(below 1/100 for every a >= 10)")
    # The trace test and sound formula for both shifted descriptions.
    for k in range(1,29):
        a=Q(k,3)
        for m,b in ((Q(1,2),Q(9,5)),(Q(5,2),Q(29,5)),(Q(3,2),Q(9,2))):
            c=Q(1,4)
            energy=a*m+b
            assert (a+c)*m+(b-c*m)==energy
            speed=lambda u:4*u/(3*(3*energy+u))
            first,second=speed(b),speed(b-c*m)
            diff=4*energy*c*m/((3*energy+b)*(3*energy+b-c*m))
            assert first-second==diff and 0<second<first<Q(1,3)
            assert (4-12*first)/(4-3*first)==a*m/energy

def ab(tag,x,z,bit):
    # Hamiltonian divided into a times the rest term, plus the pressure term.
    return mass+z,bias-4*z+(g*x if tag or bit else 0.)

def step(a,da,states,bit):
    # Evolve exactly with the generator frozen at the middle in a.
    # Its expectation for each tag is invariant during this rotation.
    mid=a+da/2
    det=mid-4
    dx=states[1][0]+states[2][0]+bit*states[0][0]
    dz=states[1][2]+states[2][2]+states[0][2]
    em=mass*mid+bias+(det*dz+g*dx)/3
    dt=da/(nu*sqrt(em))
    omega=sqrt(det*det+g*g)
    u=g/omega
    w=det/omega
    co,si=cos(2*omega*dt),sin(2*omega*dt)
    for i in range(1-bit,3):
        x,y,z=states[i]
        q=(u*x+w*z)*(1-co)
        states[i]=(co*x-si*w*y+q*u,co*y+si*(w*x-u*z),co*z+si*u*y+q*w)
    return dt

def run(bit,steps):
    states=[(0.,0.,1.),(1.,0.,0.),(0.,0.,1.)]
    da=1/steps
    eta=tau=0.
    samples=[]
    for j in range(9*steps+1):
        a=1+j*da
        if j%steps==0:
            for p in states:
                assert abs(sum(x*x for x in p)-1)<2e-9
            assert abs(sum(x*y for x,y in zip(states[1],states[2])))<2e-9
            parts=[ab(k,x,z,bit) for k,(x,y,z) in enumerate(states)]
            m,b=(sum(col)/3 for col in zip(*parts))
            E=m*a+b
            assert b-shift*m>0
            assert abs((a+shift)*m+b-shift*m-E)<1e-13
            cs=lambda u:4*u/(3*(3*E+u))
            assert cs(b)>cs(b-shift*m)>0
            # First and second Einstein equations, using v^2 and a''.
            v2=nu**2*E
            accel=nu**2*m/2
            for alt in (0.,shift):
                length=a+alt
                pressure=(b-alt*m)/(3*length**4)
                assert abs((v2-2*length*accel)/length**4-3*nu**2*pressure)<1e-18
            samples.append((a,eta,tau,(1-states[0][2])/2,m,b,cs(b),cs(b-shift*m)))
        if j<9*steps:
            dt=step(a,da,states,bit)
            eta+=dt
            tau+=dt*(a+da/2)
    return samples

if __name__=="__main__":
    proof()
    for bit in (0,1):
        low,hi=run(bit,5000),run(bit,10000)
        delta=max(abs(x[3]-y[3]) for x,y in zip(low,hi))
        assert delta<.001
        a,eta,tau,p,m,b,f,t=hi[-1]
        assert abs(p-bit)<.01
        print("Input",bit,"max difference in P(1) at ten samples < 0.001 after halving step.")
        print("Final P(1)=%.5f, proper times %.2f and %.2f; sound speed squares %.6f and %.6f"
              %(p,tau,tau+shift*eta,f,t))
        print("P(1) at a = 1,2,...,10:", " ".join("%.4f"%r[3] for r in hi))
    print("Both sources and both Einstein equations checked at sampled states.")
