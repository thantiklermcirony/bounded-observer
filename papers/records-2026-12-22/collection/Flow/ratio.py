"""A normalization-free and tilt-free three-scale comparison at z=3."""
from contrast import evaluate
from basis import *
labels=['early','nu10','rest4','joint3','cos4','cos6']
nodes=np.array([18.,24.,32.])
def point(b):
    a=evaluate(float(b))
    return a[[12,13,7,9,10,11]]**2*AS*(b/(.05*RD))**(NS-1)
def rule(p):
    assert p.min()>0
    return p[1]/np.sqrt(p[0]*p[2])
def box(r):
    return abs(1.-np.sqrt(r))/(1.+np.sqrt(r))
def main():
    print('label order',' '.join(labels))
    print('k in Mpc^-1',' '.join('%.8g'%t for t in nodes/RD))
    print('width, geometric three-point ratio, relative to early, symmetric error radius')
    for width in (0.,.05,.1):
        k,w=np.polynomial.legendre.leggauss(8) if width else (np.array([0.]),np.array([2.]))
        ys=np.array([[point(b*exp(width*q)) for b in nodes] for q in k])
        z=np.exp((w[:,None]*np.log(np.array([rule(p) for p in ys]))).sum(axis=0)/2.)
        assert np.max(abs(rule(ys[0]*nodes[:,None]**.73*3.)/rule(ys[0])-1))<1.e-12
        for row in (z,z/z[0],box(z/z[0])):
            print('%.2f'%width,' '.join('%.7g'%f for f in row))
        assert box(z[-2]/z[0])>.08
        assert abs(z[1]/z[0]-1)<.003
if __name__=='__main__':main()
