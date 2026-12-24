"""Exact endpoint-selector examples and a coherent TV counterexample."""
from fractions import Fraction as F
from math import comb, sqrt
import numpy as np

def main():
    e=F(1,1000)
    ceilings=0
    for h in (1,2,3,7,16,32):
        for L in [F(1,4),F(1),F(4)]:
            rates=[L**j/max(F(1),L)**h/(1+e*(j%2)) for j in range(h+1)]
            for u in [F(1,10**6),F(1,10),F(1),F(5),F(10**6)]:
                weights=[comb(h,j)*u**j*rates[j] for j in range(h+1)]
                for j,y in enumerate(weights):
                    truth=comb(h,j)*(u*L)**j/(1+u*L)**h
                    assert abs(y/sum(weights)/truth-1)<=e
                assert sum(weights)/(1+u)**h<=(1+e)*((1+L*u)/((1+u)*max(1,L)))**h
                ceilings+=1
    print(ceilings,'rational diagonal examples with relative accuracy 0.001')
    print('Relative ceiling halfway at 16 stages and gain 4: %.12f'%((1+e)*F(5,8)**16))
    h=16
    def trial(s):
        z=np.arange(h+1)
        v=np.array([sqrt(comb(h,j)) for j in z])*(2*s)**z/(1+4*s*s)**(h/2)
        assert abs(v@v-1)<1e-13
        w=v.copy()
        w[1],w[2]=(v[1]-v[2])/sqrt(2),(v[1]+v[2])/sqrt(2)
        a=v*v
        b=.999*a+.001*w*w
        assert abs(b.sum()-1)<1e-13 and abs(a-b).sum()/2<=.001+1e-13
        return b[2]/a[2]
    for s in np.geomspace(1e-6,1e6,241): trial(s)
    for s in (1e-2,1e-4,1e-6):
        print('s=%.0e, observed/target layer two %.6g'%(s,trial(s)))
        assert trial(s)>trial(-s)
    assert trial(1e-6)>10**7
if __name__=='__main__': main()
