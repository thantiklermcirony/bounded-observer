"""Precision tests for the inverse from the homogeneous expansion energy."""
import mpmath as mp
mp.mp.dps=110
def E(t,S):
    return mp.sqrt(m*m+t*((1-S)**2-m*m))
m=mp.mpf(1)/4
print('Equally spaced levels [0.24,0.36] and t_j=j/(L-1).')
for n in (2,3,4,5,6,8,10,12):
    L=2*n-1
    S=[mp.mpf('0.48')+mp.mpf('.24')*i/(L-1) for i in range(L)]
    A=mp.matrix([[E(mp.mpf(j)/(L-1),s) for s in S] for j in range(L)])
    sv=mp.svd(A,compute_uv=False)
    assert sv[L-1]>0
    z=mp.matrix([(i+1)**2 for i in range(L)])
    z=z/sum(z)
    fit=mp.lu_solve(A,A*z)
    assert mp.norm(fit-z)<mp.mpf('1.e-48')
    print('n=%2d L=%2d spectral condition %s'%(n,L,mp.nstr(sv[0]/sv[L-1],5)))
print('Fixed singles, distinct sums under a quadratic offset in level energy.')
for exp in (3,5,7,9):
    dz=mp.mpf(10)**(-exp)
    e=[mp.mpf(6+i)/25+dz*i*i for i in range(4)]
    assert len(set(e[i]+e[j] for i in range(4) for j in range(i+1)))==10
    aa=[e[i]+e[j] for i,j in ((0,2),(1,2),(1,3))]
    bb=[e[i]+e[j] for i,j in ((1,1),(0,3),(2,2))]
    differences=[]
    for i in range(101):
        r=mp.mpf(i)/100
        differences.append(abs(sum(r*(a-b)+E(r*r,a)-E(r*r,b) for a,b in zip(aa,bb)))/3)
    assert 0<max(differences)<=2*dz/3
    print('delta 1e-%d: max on grid %s, uniform upper %s'%(exp,mp.nstr(max(differences),6),mp.nstr(2*dz/3,6)))
print('PASS high-precision solves, uniform bounds and uniqueness stress tests')
