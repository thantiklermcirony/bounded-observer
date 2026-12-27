"""Test the predicted sign of a boundary-twist response in the finite sectors."""
import argparse
import numpy as np
import spectrum as s

def current(L,N,twist):
    # Derivative of the seam when its positive forward phase increases.
    _,_,basis,v=s.ground(L,N,twist)
    site=1<<(L-1)
    sign=(-1)**(L//2+N-1)
    forward=sum(v[basis[x^site^1]].conjugate()*v[i] for x,i in basis.items()
                if x&site and not x&1)
    return 2*(-.5j*sign*np.exp(1j*s.THETA*twist)*forward).real

def signal(L,a,b):
    return -L/s.V*np.array((current(L,a,b),current(L,b,-a)))

def run(long=False):
    print('Chiral charge inferred from the slope under one common flux. Predictions +3 +4 -5 0.')
    print('L       R3          R4          L5          L0        max vector error')
    for L in ((6,10,14,18) if long else (6,10)):
        assert abs(current(L,0,0))<1.e-10
        values=[];errors=[]
        for a,b,hand in [(2,-1,1),(1,2,1),(2,1,-1),(-1,2,-1)]:
            v=signal(L,a,b)
            if L<=10:
                for i,(N,T) in enumerate(((a,b),(b,-a))):
                    d=1.e-4
                    est=(s.ground(L,N,T+d/s.THETA)[0]-s.ground(L,N,T-d/s.THETA)[0])/(2*d)
                    assert abs(est-current(L,N,T))<2.e-8
            values.append(float(v@np.array([2,1])))
            errors.append(np.max(abs(v-hand*np.array([a,b]))))
        p,q,r,u=values
        assert abs(p*p+q*q-r*r-u*u)<1.e-6
        assert abs(5*p+3*r+4*u)<1.e-6 and abs(5*q+4*r-3*u)<1.e-6
        print(f'{L:2d}',*(f'{v:11.7f}' for v in values),f'{max(errors):12.8f}')
        s.ground.cache_clear()
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--long',action='store_true')
    run(parser.parse_args().long)
