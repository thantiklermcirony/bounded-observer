"""Test the finite instrument cancellation on generated isotropic fields.
The unknown blur is a uniform ball. Its moments are fitted, never supplied to check().
"""
import mpmath as m
from math import factorial, comb, prod
from functools import lru_cache
m.mp.dps=82
q=m.mpf
T=q(1)
P=q(48)
N=100
def poly(a,b):
    c=[q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return c

@lru_cache(None)
def weights(t0):
    # Integrate the exponential generating series after this delayed pulse.
    # Positive series at the far endpoint prevents subtractive cancellation.
    duration=T-t0
    timed=[]
    for i in range(1,7):
        p=P/i
        row=[q(0)]*(N+1)
        term=m.exp(-p*T)*duration
        for j in range(1,N+1):
            term*=duration/(j+1)
            row[j]=term
        row[0]=m.exp(-p*T)*duration
        row[N]*=m.hyp1f1(1,N+2,p*duration)
        for j in reversed(range(N)):row[j]+=p*row[j+1]
        assert m.almosteq(row[0],(m.exp(-p*t0)-m.exp(-p*T))/p,rel_eps=q('1e-73'))
        timed.append(row)
    ends=[[duration**(j+d)/factorial(j+d) for j in range(N+1)] for d in range(1,7)]
    return timed+ends

def raw(M,C,radius,pulses):
    # x = |spatial argument|^2. Powers 0..4 represent all spatial orders through 8.
    dim=len(M)
    source=[3*radius**(2*j)/((2*j+3)*factorial(2*j+1)) for j in range(5)]
    a=[[v]+[q(0)]*(dim-1) for v in source]
    coeff=[[q(0)]*(N+1) for j in a]
    for k in range(1,N+1,2):
        for j in range(5):coeff[j][k]=a[j][0]
        a=[[-m.fdot(row,a[j])+(C[i]*a[j-1][i] if j>0 else 0)
            for i,row in enumerate(M)] for j in range(5)]
    data=[[m.fsum(g*m.fdot(v,weights(t)[idx]) for g,t in pulses)
           for idx in range(12)] for v in coeff]
    # Retain the first six nodes at degrees 0,2, otherwise the first four, and all six endpoints.
    for j in range(2,5):data[j][4:6]=[None,None]
    return data,source

def check(obs,M,C):
    # Candidate A_i=1+r^2(mu_i-C_i x) after removing p^2. r=1/p.
    a,b=[1,0,M[0][0]],[1,0,M[1][1]]
    d=poly(a,b)
    d[-1]-=M[1][0]**2
    d1=[0,0]+[-C[0]*y-C[1]*x for x,y in zip(a,b)]
    d2=[0]*4+[C[0]*C[1]]
    left=[poly(b,z) for z in [d,d1,d2]]
    right=[poly(d,b),poly(d,[0,0,-C[1]])]
    table=[]
    for idx in range(6):
        p=P/(idx+1)
        modes=5 if idx<4 else 2
        y=[]
        for v in obs[:modes]:
            u=[v[idx]]
            for end in v[6:]:u.append((u[-1]-m.exp(-p*T)*end)/p)
            y.append(u)
        # Solve the triangular spatial polynomial equality for blur moments.
        den=[m.fdot(t,y[0]) for t in right]
        S=[]
        for j in range(modes):
            num=sum(m.fdot(left[k],y[j-k]) for k in range(min(3,j+1)))
            S.append((num-(den[1]*S[-1] if j else 0))/den[0])
        table.append(S)
    return table[0],max(abs(v-table[0][j]) for row in table[1:] for j,v in enumerate(row))

def main():
    indices=[(i,j,k) for i in range(9) for j in range(9-i) for k in range(9-i-j) if j+k<=4]
    assert len(indices)==95
    assert sum(12 if sum(a)<=2 else 10 for a in indices)==970
    for k in range(1,9):
        powers=[0]+list(range(k if k<=2 else k+4,k+9,2))
        A=m.matrix([[j**i for i in powers] for j in range(1,len(powers)+1)])
        assert abs(m.det(A))>1
    print('95 spatial indices. 970 fixed integrals. Eight interpolation ranks checked.')
    base=[[2,-1],[-1,2]]
    C=[1,4]
    rotations=[(q('.35'),[(q('1.2'),q('.08'))]),
        (q('.62'),[(q('.21'),q('.03')),(q('1.42'),q('.49'))])]
    for radius,pulse in rotations:
        data,real=raw(base,C,radius,pulse)
        recovered,residual=check(data,base,C)
        gap=max(abs(v-w) for v,w in zip(real,recovered))
        assert max(gap,residual)<q('1e-60'),(gap,residual)
        print('Radius',float(radius),' pulses',len(pulse),' blur moments recovered below 1e-60.')
        for wrong in ([1,3],[1,5]):
            _,miss=check(data,base,wrong)
            assert miss>q('1e-8')
            print(' Trial speed squared',wrong[1],' mismatch',m.nstr(miss,7))
        for g in [0,1]:
            actual=[[2,-1,0],[-1,2,-g],[0,-g,3]]
            o,_=raw(actual,[1,4,3],radius,pulse)
            _,miss=check(o,base,C)
            if g==0:assert miss<q('1e-60')
            else:assert miss>q('1e-13')
            print(' Third field link',g,' mismatch',m.nstr(miss,7) if g else '<1e-60')
    print('Generated radial restriction. Unused temporal nodes were masked before the test.')

if __name__=='__main__':main()
