"""Fixed local interactions, finite alphabet, same temperature cost and different answers."""
from itertools import product
from math import sqrt,pi,exp
import numpy as np

def table(x,y,s):
    return [x[i] if not t else y[i]^(x[i]&x[i+1]) for i,t in enumerate(s)]

def generator(f):
    return np.array([[.75,sqrt(3)/4],[sqrt(3)/4,.25+f]])

def unit(f,t):
    w,V=np.linalg.eigh(generator(f))
    return (V*np.exp(-2j*pi*w*t))@V.T

def phase(x,y,s):return (-1)**(sum(table(x,y,s)))

def tests():
    # Complementary blocks are related by energy reflection and a sign change.
    Z=np.diag([1,-1])
    assert np.linalg.norm(generator(1)-(1.5*np.eye(2)-Z@generator(0)@Z))<1e-12
    for t in [0,.014,.25,.5,.7,.936,1]:
        assert np.max(abs(abs(unit(0,t))**2-abs(unit(1,t))**2))<1e-12
    for f in range(2):
        assert np.linalg.norm(unit(f,1)-np.eye(2)*(-1)**f)<1e-12
        amp=unit(f,.5)[0,0]
        assert abs(amp+.5*(1j**f))<1e-12
    print('Reflected two-level clocks. Same read probabilities and opposite full phases.')
    print('Half return 1/4. Surviving logical amplitudes -1/2 and -i/2.')
    for r in range(1,6):
        strings=list(product(range(2),repeat=r))
        inputs=list(product(range(2),repeat=r+1))
        labels={}
        for s in strings:
            hist=dict.fromkeys(strings,0)
            for x,y in product(inputs,strings):
                code=tuple(table(x,y,s));hist[code]+=1
            assert set(hist.values())=={2**(r+1)}
            # At x=zero the y phase is precisely the Walsh character of s.
            labels[s]=np.array([phase((0,)*(r+1),y,s) for y in strings])/sqrt(2**r)
            # Logical entanglement of x from the all-plus product state on the ports.
            A=np.array([phase(x,(0,)*r,s) for x in inputs])/sqrt(2**(r+1))
            for j in range(r):
                assert np.linalg.matrix_rank(A.reshape(2**(j+1),-1))==1+s[j]
        M=np.stack(list(labels.values()))
        assert np.linalg.norm(M@M.T-np.eye(len(M)))<1e-10
        print('links',r,'programs',len(strings),'conditional width',1.5*r,
              'equal multiplicity',2**(r+1),'all cuts and orthogonal replies confirmed')
    # For two links build the actual time evolution for each conserved bit string.
    r=2
    for s in product(range(2),repeat=r):
        spectra=[]
        timers={}
        for x,y in product(product(range(2),repeat=r+1),product(range(2),repeat=r)):
            a,b=table(x,y,s)
            H=np.kron(generator(a),np.eye(2))+np.kron(np.eye(2),generator(b))
            e,V=np.linalg.eigh(H);spectra.extend(e)
            out=(V*np.exp(-2j*pi*e))@V.T
            assert np.linalg.norm(out-np.eye(4)*phase(x,y,s))<1e-12
            assert abs(H[0,0]-1.5)<1e-12 and abs((H@H)[0,0]-2.625)<1e-12
            for i in (1,4,7):
                prob=abs((V*np.exp(-2j*pi*e*i/11))@V.T)**2
                if i not in timers:timers[i]=prob
                assert np.linalg.norm(prob-timers[i])<1e-12
        assert abs(sum(exp(-e) for e in spectra)-8*(1+exp(-.5)+exp(-1)+exp(-1.5))**2)<1e-9
    print('Two links. 128 sectors, complete return, common first two moments and Gibbs sum at beta=1.')
    # Falsification control. An X reading of one timer at half period sees the sign.
    vals=[]
    for f in (0,1):
        v=unit(f,.5)[:,0]
        vals.append(float(abs(v[0]+v[1])**2/2))
    assert abs(abs(vals[1]-vals[0])-sqrt(3)/2)<1e-12
    print('Complementary measurement breaks the tie. Plus rates %.9f and %.9f.'%tuple(vals))

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    tests()
