"""Subset countermodels and generic timing. No observed data."""
from fractions import Fraction as F
from math import cos,sqrt,pi,fsum
from short import prepare,step,dot

def setting(p):
    b=p*p+(1-p)**2/2
    c1=2*p*(1-p)
    c2=(1-p)**2/2
    return b,c1,c2

def weights(s):
    return (1-cos(s*sqrt(3)))**2/36

def deficit(p):
    b,c1,c2=setting(p)
    K=b*b+(c1*c1+c2*c2)/2
    return (1-b)**2/2-(K-b*b)

def main():
    for j in range(17):
        v=[int(i==j) for i in range(17)]
        for i in range(4):
            a=[int(t==i) for t in range(4)]
            assert step(step(v,a),a)==(v if j<16 else [0]*17)
            for k in range(i):
                b=[int(t==k) for t in range(4)]
                assert step(step(v,a),b)==[-x for x in step(step(v,b),a)]
    print("All toggles checked on the 17 basis vectors.")
    v=prepare(3)
    assert v==prepare(3,'edge')
    h=[1,0,0,1]
    f=[int(i==15) for i in range(17)]
    x=[int(i==16) for i in range(17)]
    u=step(f,h)
    assert dot(v,u)**2==1 and dot(u,u)==2 and dot(v,v)==4
    assert step(u,h,'edge')==[2*z for z in f]
    assert step(f,h,'edge')==[a+b for a,b in zip(u,x)]
    assert step(x,h,'edge')==f
    print("Unnormalized three-state chain and initial overlap verified.")
    for j in range(101):
        p=F(j,900)
        assert deficit(p)==p*(1-p)**3
    assert deficit(F(1,9))==F(512,6561)
    print("101 rational tests. Peak weight 1/9 and deficit 512/6561.")
    # Simulated empirical moments at non-resonant setting steps.
    print("Pulse fraction     weight      exact limit   8192 settings")
    for j in range(5):
        p=weights(pi*j/(4*sqrt(3)))
        hits=[(p+(1-p)*cos(r*sqrt(2)))**2 for r in range(1,8193)]
        b=fsum(hits)/len(hits)
        K=fsum(x*x for x in hits)/len(hits)
        trial=(1-b)**2/2-(K-b*b)
        print(f"{j/4:12.2f}   {p:12.8f}    {deficit(p):12.8f}   {trial:12.8f}")
        assert abs(trial-deficit(p))<.0002
    print("PASS. Synthetic leading probabilities.")
if __name__=="__main__": main()
