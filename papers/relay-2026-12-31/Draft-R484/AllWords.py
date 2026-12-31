"""Private R484 lead. No modulo word length cutoff. Exact finite quotient traversal."""
import numpy as np
from fractions import Fraction as Q
I=np.eye(2,dtype=int)
Z=np.diag([1,-1]);X=np.array([[0,1],[1,0]])
D=4
E=np.eye(D,dtype=int)
A0,A1=np.kron(Z,I),np.kron(I,Z)
B0,B1=np.kron(Z,I),np.kron(X,I)
def key(p):return tuple(int(x) for z in p for x in z.ravel())
seen={}; todo=[(E,E)]
while todo:
 p=todo.pop()
 if key(p) in seen:continue
 seen[key(p)]=p
 for a,b in [(A0,B0),(A1,B1)]:
  todo.append((p[0]@a,p[1]@b))
assert len(seen)==8
pairs=list(seen.values())
sgns=[]
for a,b in pairs:
 assert np.array_equal(a.T@a,E) and np.array_equal(b.T@b,E)
 assert int(a.trace())**2==int(b.trace())**2
 sgns.append(1 if next(int(x) for x in b.ravel() if x)>0 else -1)
for i,(a,b) in enumerate(pairs):
 for j,(c,d) in enumerate(pairs):
  assert int((a.T@c).trace())==sgns[i]*sgns[j]*int((b.T@d).trace())
  for k,(g,h) in enumerate(pairs):
   def triple(x,y,z):return int((x.T@y).trace()*(y.T@z).trace()*(z.T@x).trace())
   assert triple(a,c,g)==triple(b,d,h)
print('All 8 joint images, all 64 pair scores and all 512 triangle products agree.')
print('Overlaps agree up to a sign at each word, implying equal cyclic overlap products of every length.')
for x,y in [(A0,A1),(B0,B1)]:
 k=int((x@y.T@x.T@y).trace())
 f=Q(D**3-5*D-k,6*(D**3-D))
 print('I,gate1,gate2: S=T=0, K',k,'J',1-Q(k,D),'F',f)
