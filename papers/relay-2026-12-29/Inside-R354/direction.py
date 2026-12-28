"""A single interaction can tilt the population in either direction. No dropped outputs."""
from fractions import Fraction as F
from itertools import product
def tr(M):return tuple(zip(*M))
def mul(A,B):
    return tuple(tuple(sum(i*j for i,j in zip(row,col,strict=True)) for col in tr(B)) for row in A)
def eye(n):return tuple(tuple(int(i==j) for j in range(n)) for i in range(n))
def unit(a,b,at_destination):
    # For site i and clean flag zero rotate by the local pair of amplitudes.
    # If flag is now one, interchange the two sites. Within a pair: fail, return.
    table=(b,a) if at_destination else (a,b)
    M=[[0]*4 for _ in range(4)]
    for i,(f,r) in enumerate(table):
        M[2*i][2*i]=f; M[2*i][2*i+1]=-r
        M[2*(1-i)+1][2*i]=r; M[2*(1-i)+1][2*i+1]=f
    return tuple(map(tuple,M))
def transition(U,full=False):
    return tuple(tuple(sum(U[2*j+g][2*i+h]**2 for g in (0,1) for h in range(1+int(full)))/(1+int(full)) for j in (0,1)) for i in (0,1))
def stat(x,y,dest):
    return ((x/(x+y),y/(x+y)),) if dest else ((y/(x+y),x/(x+y)),)
pairs=[(F(n*n-1,n*n+1),F(2*n,n*n+1)) for n in range(1,11)]
start=((F(1,2),F(1,2)),)
count=0
for a,b,dest in product(pairs,pairs,(True,False)):
    U=unit(a,b,dest)
    assert mul(U,tr(U))==eye(4)==mul(tr(U),U)
    P=transition(U); x,y=a[1]**2,b[1]**2
    z,w=(y,x) if dest else (x,y)
    assert P==((1-z,z),(w,1-w))
    stationary=stat(x,y,dest)
    assert mul(stationary,P)==stationary
    assert mul(start,transition(U,True))==start
    if x+y<2:
        cur=start
        for k in range(6):
            assert cur[0][0]==stationary[0][0]+(F(1,2)-stationary[0][0])*(1-x-y)**k
            cur=mul(cur,P)
    count+=1
print(count,"rational unitary checks. Fresh flag transitions, stationary weights, relaxation and mixed flag passed.")
for dest in (True,False):
    a,b=pairs[0],pairs[1]
    U=unit(a,b,dest)
    P=transition(U)
    x,y=a[1]**2,b[1]**2
    assert (x,y)==(1,F(16,25))
    fresh=mul(mul(start,P),P)[0][0]
    same=mul(start,transition(mul(U,U)))[0][0]
    print("target" if dest else "departure","first",str(mul(start,P)[0][0]),"second",str(fresh),"same flag second",str(same),"stationary",str(stat(x,y,dest)[0][0]))
    assert fresh!=same
