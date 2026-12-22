"""Three physical Hamiltonians under the same one-step task."""
import numpy as np
from math import pi,log,ceil
from receiver import generator,solve,location,theory
I=np.eye(2)
X=np.array([[0.,1.],[1.,0.]])
P=np.diag([0.,1.])
def prod(a,b,c):
    return np.kron(np.kron(a,b),c)

def devices(t):
    copy=np.array([[0,0],[0,1]])
    direct=generator(copy,2,t,2*pi/t)
    separate=pi/(2*t)*(prod(I,I,I-X)+prod(P,I-X,I))
    joint=pi/(2*t)*(prod(I,I,I)-prod(I,X,X)+prod(I-P,I-X,I))
    return direct,separate,joint

def run(H,t):
    E,D,state=solve(H,2,2,2)
    def read(s):
        probs=abs(state(s*t))**2
        p0,p1=[probs[location(i,1,1,2,2),i] for i in range(2)]
        return p0,p1,p1-p0
    for i in (0,1):
        assert abs(abs(state(t)[location(i,i,1,2,2),i])**2-1)<2e-12
        assert abs(abs(state(2*t)[location(i,0,0,2,2),i])**2-1)<2e-12
    return (E[-1]-E[0])*t/pi,D,read

if __name__=='__main__':
    print('Width is shown as tW/pi. At half a tick the event is source retained, receiver 1, clock 1.')
    print('t     model         width    D(nats)    control   signal  difference')
    for t in (.625,1,2.5):
        for num,H in enumerate(devices(t)):
            width,D,read=run(H,t)
            assert abs(width-2)<2e-12
            expected=theory(2,2,t,2*pi/t)
            assert abs(D-expected)<2e-12 if not num else D>expected
            name=('optimal','separate','joint pair')[num]
            q0,q1,contrast=read(.5)
            print(f'{t:4.3f} {name:13} {width:4.1f}    {D:8.6f}   {q0:6.4f}    {q1:6.4f}    {contrast:6.4f}')
            for s in np.linspace(-1,2,301):
                p0,p1,c=read(s)
                d=np.sin(pi*s/2)**2
                assert abs(c-(d**2 if num else d))<3e-12
                assert abs(p0-(d*(1-d) if num==2 else 0))<3e-12
    width,D,read=run(3*devices(1)[1],1)
    actual=read(1/3)[2]
    assert abs(actual-1)<2e-12
    print('Counterexample at width %.1f with exact end and reset: contrast at 1/3 is %.4f instead of 0.0625.'%(width,actual))
    print('Independent fresh trials per input for each one-sided 5% error target (Hoeffding)')
    for drift in [0,.025,.05]:
        print('absolute contrast drift <= %.3f   N = %d'%(drift,ceil(log(20)/(.125-drift)**2)))
