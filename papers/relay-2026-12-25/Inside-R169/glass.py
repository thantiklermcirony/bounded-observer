"""Ratios of the two published Brillouin shifts. No inferred confidence levels."""
from fractions import Fraction as F

# Figures 4 and 5 in doi:10.1364/OE.24.000319. Units 0.01 GHz.
rows=[("Fused quartz",2603,15,1590,11),("Borosilicate glass",2447,11,1473,13)]
def f(r): # one longitudinal and two degenerate shear polarizations
    x=r*r
    return 2*(x-1)**2/(x+2)**2
def run():
    for name,L,u,S,v in rows:
        lo,mid,hi=F(L-u,S+v),F(L,S),F(L+u,S-v)
        assert 1<lo<mid<hi and F(23,100)<f(lo)
        print(name)
        for label,a,b,c in [('shift ratio',lo,mid,hi),('relative variance',f(lo),f(mid),f(hi)),
                            ('gap log argument',lo**2,mid**2,hi**2)]:
            print(label,'%.6f %.6f %.6f'%(float(a),float(b),float(c)))
        eps=F((L-u)-(S+v),(L-u)+(S+v))
        assert eps>F(23,100)
        print('Least further symmetric fractional expansion for contact %.6f'%float(eps))
    print('Exact sensitivity arithmetic. Display rounded. Same scattering factor assumed.')
if __name__=='__main__':run()
