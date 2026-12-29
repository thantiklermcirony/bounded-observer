"""R403. Joint sector compression, full distributions and a product control."""
import itertools
from math import pi, cos
import numpy as np
from loops import Motion, route, spectrum, near, Z, X, I
from tests import kron, push, unitary, test

T=pi/2
def sectors(signs):
    identity=np.eye(len(signs[0]))
    result={}
    for signs0 in itertools.product((-1,1),repeat=len(signs)):
        p=identity
        for a,s in zip(signs0,signs):
            p=p@((identity+a*s)/2)
        near(p@p,p)
        if np.trace(p).real>.5:
            result[signs0]=p
    near(sum(result.values()),identity)
    return result

def check(d,b,alternative=False):
    h,obs,left,right,_=route(d,b,alternate=alternative,mix=True)
    motion=Motion(h)
    m=spectrum(d,alternative)
    def C(t):
        return sum(w*cos(t*k) for k,w in m.items())
    projectors=sectors(obs)
    assert len(projectors)==2**len(obs)
    count=0
    for ratio in [0.,.23,.5,.77,1.,1.93,2.,3.07]:
        t=ratio*T
        evolved=motion.at(t)
        c=C(t)
        p=c*c-C(t-T)*C(t+T)
        # Directly test every nonzero input sector against every output projector.
        # Equality of matrices tests arbitrary states, including coherent ones.
        after={s:evolved(P) for s,P in projectors.items()}
        blank={}
        for old,P in projectors.items():
            total=0.
            for new,Q in after.items():
                delta=tuple(a*z for a,z in zip(old,new))
                a=delta[left[0]]
                same=all(delta[i]==a for i in left)
                if right:
                    b0=delta[right[0]]
                    same &= all(delta[i]==b0 for i in right)
                    expected=(1+(a+b0)*c+a*b0*p)/4 if same else 0.
                else:
                    expected=(1+a*c)/2 if same else 0.
                comp=P@Q@P
                near(comp,expected*P)
                blank[delta]=blank.get(delta,0.)+np.trace(comp).real/len(h)
                total+=expected
                count+=1
            near(total,1.)
        near(sum(blank.values()),1.)
        if ratio==1:
            support={k for k,v in blank.items() if v>1e-8}
            assert len(support)==2
            for delta in support:
                near(blank[delta],.5)
                assert len(set(delta))==(1 if d%2 else 2)
        # One-station conditional probability, with no other signs measured.
        for s in obs:
            for a in (1,-1):
                P=(np.eye(len(h))+a*s)/2
                near(P@evolved(s)@P,a*c*P)
    return count

def control():
    # Same local return and one-station conditional law. At T the three
    # product clocks independently redraw their signs after joint readings.
    h=kron(Z,I,I)+kron(I,Z,I)+kron(I,I,Z)
    s=(Z+X)/np.sqrt(2)
    signs=[kron(s,I,I),kron(I,s,I),kron(I,I,s)]
    motion=Motion(h)
    obs=sectors(signs)
    for t in (0.,.12,T/2,T,1.27*T):
        at=motion.at(t)
        for a in signs:
            for z in (-1,1):
                p=(np.eye(len(h))+z*a)/2
                near(p@at(a)@p,z*cos(t)**2*p)
        if t==T:
            for p in obs.values():
                for q in obs.values():
                    near(p@at(q)@p,p/8)
    # Compare the strengthened score bound in the two models.
    for h0,s0,expected in [(h,signs,.25),(*route(2,2)[:2],2/3)]:
        table,_=test(h0,s0,T/2,T)
        near(table.diagonal(),0.)
        near(table.sum()/6,expected)
        tick=Motion(h0).at(T)
        delta2=0.
        p0=sectors(s0)
        for a,P in p0.items():
            for b,Q in p0.items():
                change=sum(x*y for x,y in zip(a,b))
                delta2+=change**2*np.trace(P@tick(Q)).real/len(P)
        near(delta2,3 if expected==.25 else 1)

if __name__=="__main__":
    models=[(1,3),(2,2),(2,3),(3,2),(4,2),(5,2),(3,2,True),(4,2,True)]
    n=sum(check(*args) for args in models)
    print(f"{len(models)} mixed-basis collective systems, {n} sector-to-sector matrix identities.")
    print("All two-group transition laws and one-sign compressions passed.")
    print("At T each model has exactly two complementary equiprobable patterns.")
    control()
    print("Same one-sign laws in the independent control. Eight patterns at T.")
    print("Second-order four-time means: independent 1/4, collective 2/3.")
    print(f"Cubic example, no split in ten half steps: {(5/8)**10:.9f}")
    print(f"Independent control matches some fixed split in five full steps: {3/4**5:.9f}")
