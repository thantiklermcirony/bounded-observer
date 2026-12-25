"""Supplementary symbolic checks for Four.md and Many.md. Requires SymPy."""
import sympy as s
from math import comb, factorial
from itertools import product


def main():
    U,b,p,q,r,d,f,g=s.symbols('U b p q r d f g')
    z=b+p/U
    dz=d+q/U-p**2/U**3
    ddz=f+r/U-3*p*q/U**3+3*p**3/U**5
    A=s.Poly(s.expand(U**7*((g*g-z*z)*ddz+3*z*dz**2)),U)
    assert A.nth(0)==0 and A.nth(1)==-3*b*p**4
    t,m,w=s.symbols('t m w',positive=True)
    rad=s.sqrt(m*m+(g*t+w)**2)
    v,h,c,q4,q5=[s.diff(rad,t,n) for n in range(1,6)]
    assert s.simplify((g*g-v*v)*c+3*v*h**2)==0
    assert s.simplify(9*h**2*q5-45*h*c*q4+40*c**3)==0
    print('Radical derivative, mixed coefficient and fifth derivative identity verified.')
    x,y,z,a,b,c=s.symbols('x y z a b c')
    def move(h):
        return sum(l*s.diff(h,i) for i,l in zip([x,y,z],[a,b,c]))
    assert s.expand(move(move(x*y*z))-2*(a*b*z+b*c*x+a*c*y))==0
    print('Fourth direction excludes the cubic with three nonzero components.')
    for d in [3,9]:
        pts=[(i,n-i) for n in range(d+1) for i in range(n+1)]
        assert len(pts)==comb(d+2,2)
        for i,(x,y) in enumerate(pts):
            for j,(u,v) in enumerate(pts):
                val=comb(x,u)*comb(y,v)*factorial(u)*factorial(v)
                if j>i:assert val==0
                if j==i:assert val>0
        print('Triangular evaluation, degree',d,'directions',len(pts))
    # Check the contraction for arbitrary symmetric T in dimension three.
    T=s.Matrix([[a,b,c],[b,d,f],[c,f,g]])
    H=s.Matrix([[4,2,1],[2,5,-1],[1,-1,4]])
    G=H.inv()
    for i,l in product(range(3),repeat=2):
        result=sum(G[j,k]*(T[i,l]*H[j,k]-T[i,k]*H[j,l]+T[j,l]*H[i,k]-T[j,k]*H[i,l])
                   for j,k in product(range(3),repeat=2))
        assert s.expand(result-3*T[i,l]+(G*T).trace()*H[i,l])==0
    print('Nine mixed-derivative contractions at one nondiagonal Hessian.')
    print('PASS')


if __name__=='__main__':
    main()
