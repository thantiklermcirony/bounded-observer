"""Two pairs of null fronts. Exact rational matrix checks with SymPy."""
import sympy as sy
Q=sy.Rational
E=sy.eye(4)
G=sy.diag(1,-1,-1,-1)
e,x,y,z=[E[:,i] for i in range(4)]
def exterior(a,b):
    return (a*b.T-b*a.T)*G
def bracket(A,B):return A*B-B*A
def rank(ms):return sy.Matrix.hstack(*(m.reshape(16,1) for m in ms)).rank()
def generated(a,b):
    out=[a,b]
    for X in out:
        for Y in (a,b):
            w=bracket(X,Y)
            if rank(out+[w])>len(out):out.append(w)
    return out
K1,K2,K3=[exterior(a,e) for a in (x,y,z)]
J1,J2,J3=[exterior(a,b) for a,b in [(y,z),(z,x),(x,y)]]
v=(5*e-4*z)/3
n=(3*x+4*y)/5
X=K1
Y=15*exterior(n,v)
assert Y==15*K1+20*K2-16*J1+12*J2
T=bracket(X,bracket(X,Y))
assert T==20*K2+12*J2 and Y-T-15*X==-16*J1
assert bracket(X,bracket(J1,T))==20*J2-12*K2
assert sy.Matrix([[20,12],[-12,20]]).det()==544
assert len(generated(X,Y))==6 and len(generated(X,K2))==3
print('stationary dimension 3, skew dimension 6, separating determinant 544')
U=sy.Matrix.hstack(e+x,e-x,v+n,v-n)
assert U.det()!=0
U=U*sy.diag(*(1/u for u in U[0,:]))
A=U.T*G*U
assert A.diagonal()==sy.zeros(1,4)
assert all(A[i,j]>0 for i in range(4) for j in range(4) if i!=j)
def contacts(C,i,j):
    return E[:,i]*C[j,:]/C[j,i]-E[:,j]*C[i,:]/C[i,j]
# Reconstruct a form and check Lie rank using only the measured table.
C=sy.diag(7,3,2,5)*A
D=sy.diag(1,*(C[0,i]/C[i,0] for i in range(1,4)))
assert D*C==7*A
mats=generated(contacts(C,0,1),contacts(C,2,3))
assert len(mats)==6 and all(M.T*D*C+D*C*M==sy.zeros(4) for M in mats)
print('4 contacts, 2 pairs, recovered Gram determinant after row calibration',A.det())
print('null directions',U.T.tolist())
for omit in range(4):
    three=U[:,[i for i in range(4) if i!=omit]]
    s,=(three.T*G).nullspace()
    assert (s.T*G*s)[0]<0
    altered=G+Q(1,10)*(G*s*s.T*G)/(-(s.T*G*s)[0])
    assert (altered-G)*three==sy.zeros(4,3) and altered!=G
    assert altered.inv()[0,0]>0
    assert altered*U[:,omit]!=G*U[:,omit]
print('All four omissions permit a change in the hidden direction.')
