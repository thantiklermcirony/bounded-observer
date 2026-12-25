"""Joint.common example. Field axes first, then independent quantum check."""
import numpy as np
from spread import ga,K,I,probe,ip
from fractions import Fraction as F
from itertools import product
# Rows are the velocity, acting on basis settings. No metric in the reconstruction.
a=[F(5,2),F(7,4),F(3,2)]
b=[F(3,2),F(9,4),F(5,2)]
u=[[F(5,2),F(3,4),F(-1,2)],[F(3,2),F(7,4),F(1,2)],[F(1,2),F(3,4),F(3,2)]]
w=[(x-y)/2 for x,y in zip(a,b)]
s=[(x+y)/2 for x,y in zip(a,b)]

def field():
    G=[[s[i]*(u[i][j]-w[j]) for j in range(3)] for i in range(3)]
    for i,j in product(range(3),repeat=2):
        assert G[i][j]==G[j][i]
        S=s[i]*u[i][j]-a[i]*w[j]
        assert G[i][j]==S+w[i]*w[j]
        if i==j:assert S==a[i]*b[i]
    return G

def run():
    G=field()
    p=[1,-2,3]
    def sq(p):return sum(G[i][j]*p[i]*p[j] for i,j in product(range(3),repeat=2))
    for i in range(3):
        for n in product(range(-3,4),repeat=3):
            tilt=sum((x-y)*z for x,y,z in zip(u[i],w,n))
            assert tilt**2<=sq(n)
    x=sq(p)
    print('Static prediction',[[int(z) for z in row] for row in G])
    print('Oblique probe',p,'squared shift',x,'frequency shift',sum(x*y for x,y in zip(w,p)))
    # An independent two-block microscopic realization.
    axes=[K(I,z) for z in [2*ga[0],ga[0]+np.sqrt(3)*ga[1],
                          2/np.sqrt(3)*ga[1]+np.sqrt(8/3)*ga[2]]]
    rest=K(np.diag([1.,3.]),ga[3])
    d,t,e,_=probe(rest,axes)
    assert max(abs(v) for v in [d,t,*e])<1e-10
    gg=np.array([[ip(c,z) for z in axes] for c in axes])
    assert np.allclose(gg,np.array(G,float))
    for mult in (1,2,-1):
        h=rest+sum(mult*r*z for r,z in zip(p,axes))
        assert np.allclose(h@h,rest@rest+float(x)*mult**2*np.eye(8))
    print('Measured squared energies at p after drift removal',int(x)+1,int(x)+9)
    # Use the same axis norms but substitute an independently isotropic microscopic cone.
    assert sum((s[i]*p[i])**2 for i in range(3))!=x
    assert (s[0]+u[0][1]-w[1])**2>s[0]**2+s[1]**2
    print('Alternative cone matches every axis but fails the first transverse support.')
    print('PASS. 1029 rational supporting inequalities and numerical matrix verification.')
if __name__=='__main__':run()
