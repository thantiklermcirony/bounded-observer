"""Rational checks of the missing comparison lower bound. Python standard library."""
from fractions import Fraction as F
from math import prod,sqrt
from itertools import product

def momA(t,n):
    return ((t/(1+t))**n+(t/(11+t))**n)/2

def momB(t,n):
    # Sum the two conjugate terms without ever rounding the square root.
    h=t+19
    norm=h*h-16*22
    pair=(2*h if n==1 else 2*(h*h+16*22))*t**n/norm**n
    return pair/8+F(3,4)*(t/(t+3))**n

def two(moment,t):
    s=[F(1),F(t)]
    f,h=([moment(v,n) for v in s] for n in [1,2])
    assert f==[F(7,24),F(17,24)] and h==[F(37,288),F(157,288)]
    p=[a/(a+b) for a,b in zip(f,h,strict=True)]
    assert p==[F(84,121),F(204,361)] and [a*b for a,b in zip(p,f)]==[F(49,242),F(289,722)]
    cross=(t*f[0]-f[1])/(t-1)
    # F=p0*p1*(1+cross/sqrt(f0*f1))^2. The cross entry is rational.
    return cross, float(prod(p))*(1+float(cross)/sqrt(float(prod(f))))**2

def solve_pd(A,b):
    # Exact elimination on a symmetric matrix with all pivots positive.
    n=len(b)
    assert all(A[i][j]==A[j][i] for i,j in product(range(n),repeat=2))
    rows=[list(r)+[v] for r,v in zip(A,b,strict=True)]
    for i in range(n):
        if rows[i][i]<=0:return None
        r=[x/rows[i][i] for x in rows[i]]
        for j,y in enumerate(rows):
            if i!=j:rows[j]=[a-y[i]*x for a,x in zip(y,r)]
        rows[i]=r
    return [r[-1] for r in rows]

def instance(vals,s,weights):
    n=len(s)
    I=range(n)
    f,h=([sum(w*(t/(t+l))**k for w,l in zip(weights,vals)) for t in s] for k in [1,2])
    def forms(z):
        H=[[h[i] if i==j else (z[j]*f[i]-z[i]*f[j])/(z[j]-z[i]) for j in I] for i in I]
        M=[[z[j]*(f[i]-H[i][j]) for j in I] for i in I]
        return H,M
    H,M=forms(s)
    c=solve_pd(H,f)
    assert c is not None and solve_pd(M,s) is not None
    assert sum(c[i]*f[i] for i in I)==1
    for i,t in enumerate(s):
        assert c[i]==-prod(-t-l for l in vals)/(t*prod(v-t for v in s if v!=t))
    def cut(S):
        d=2*sum(c[i]*c[j]*s[i]*s[j]*(f[i]-f[j])/(s[j]-s[i])**2
                for i in S for j in I if j not in S)
        if d==0:return False
        for k in range(2,95,2):
            a=1+F(1 if d>0 else -1,10**k)
            z=[t*a if i in S else t for i,t in enumerate(s)]
            A,B=forms(z)
            p=solve_pd(A,f)
            q=solve_pd(B,z)
            if p is None or q is None:continue
            delta=1-sum(p[i]*f[i] for i in I)
            if delta<=0:continue
            # New last diagonal makes Schur complement exactly 1.
            b=1+delta*sum(q[i]*z[i] for i in I)
            assert b>1
            for i,j in product(I,repeat=2):
                if (i in S)==(j in S):assert H[i][j]==A[i][j]
                else:assert H[i][j]!=A[i][j]
            return True
        raise ArithmeticError("No positive rational witness found")
    return cut

if __name__=='__main__':
    a,x=two(momA,11)
    b,y=two(momB,9)
    assert a!=b and x>y
    print(f'Identical probabilities. Cross entries {a} and {b}. Squared overlaps {x:.8f} and {y:.8f}.')
    for n in range(2,7):
        s=[F(i*i+2) for i in range(1,n+1)]
        levels=[F(2*i+1,2) for i in range(n)]
        w=[F(i+1,n*(n+1)//2) for i in range(n)]
        cut=instance(levels,s,w)
        count=sum(cut({j for j in range(n-1) if mask&(1<<j)}) for mask in range(1,2**(n-1)))
        assert count==2**(n-1)-1
        print(f'{n} settings. Every cut has a positive rival. {count} rational witnesses.')
    s=[F(1,2),F(1),F(2)]
    assert not instance(s,s,[F(1,3)]*3)({1})
    print('Exception retained. The symmetric middle cut has zero first derivative.')
    # Only the outer pair is measured, so s=[1/2,a,2] up to common scale.
    # The augmented determinant depends on a only in the middle row/column.
    # Clearing (a-2)^2(2a-1)^2 gives degree <=4. Five points certify the polynomial.
    from itertools import permutations
    def det(A):
        return sum((-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))
                   *prod(A[i][p[i]] for i in range(4)) for p in permutations(range(4)))
    f,h=([sum((t/(t+l))**k for l in s)/3 for t in s] for k in [1,2])
    for a in (F(1,3),F(3,4),F(1),F(3,2),F(3)):
        z=[s[0],a,s[2]]
        A=[[h[i] if i==j else (z[j]*f[i]-z[i]*f[j])/(z[j]-z[i])
            for j in range(3)]+[f[i]] for i in range(3)]+[f+[F(1)]]
        assert det(A)*(a-2)**2*(2*a-1)**2==-7*(a-1)**2*(394*a*a+723*a+394)/1822500
    print('Symmetric case resolved. Five rational evaluations certify a quartic. Only a=1 is feasible.')
