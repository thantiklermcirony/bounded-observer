"""Which part of a spin and a qubit can a reader see without a clock?
The compressed coordinates and their pullback are from turn.py.
All operations below use arbitrary precision integers.
"""
from turn import channel, pairmul, zeros
import numpy as np

def full():
 W,d,_,_,J,P=channel(3,4)
 assert d==24
 a=(J,zeros(20,4));rows=[]
 for j in range(20):
  b,c=[P@x for x in a]
  # Real/imag parts of the moment. Contract the spin against
  # |0><0|, |1><1|, X, Y in the scaled spin basis.
  for u,v in [(b,c),(c,-b)]:
   h=[u[0:2,0:2],u[2:,2:],u[2:,0:2]+u[0:2,2:],v[2:,0:2]-v[0:2,2:]]
   l=[v[0:2,0:2],v[2:,2:],v[2:,0:2]+v[0:2,2:],-u[2:,0:2]+u[0:2,2:]]
   # The source matrix basis is I, X, Y, Z in each block.
   rows.append([int(x) for m,n in zip(h,l) for x in (m[0,0]+m[1,1],m[0,1]+m[1,0],n[1,0]-n[0,1],m[0,0]-m[1,1])])
  a=pairmul(W,a)
 return np.array(rows,object)

def detint(A):
 a=A.tolist()
 v=1
 sgn=1
 for j in range(len(a)-1):
  z=next(i for i in range(j,len(a)) if a[i][j])
  if z!=j:
   a[z],a[j]=a[j],a[z]
   sgn=-sgn
  for i in range(j+1,len(a)):
   for l in range(j+1,len(a)):
    a[i][l],rem=divmod(a[i][l]*a[j][j]-a[j][l]*a[i][j],v)
    assert not rem
  v=a[j][j]
 return sgn*a[-1][-1]

def main():
 H=full()
 assert H.shape==(40,16)
 for j in [0,4,8]:
  assert all(3*H[:,j+1]==4*H[:,j+3])
 assert not H[:,[12,14]].any()
 assert all(4*H[:,13]+3*H[:,15]==0)
 print("All powers 0..19, six missing real directions verified")
 I=[0,2,3,4,6,7,8,9,10,11]
 L=[0,1,2,4,5,6,8,9,10,13]
 g=detint(H[I][:,L])
 assert g%65537==58955
 print("Row indices",I,"column indices",L)
 print("Exact determinant",g)
 print("Residue modulo 65537",g%65537)
 print("Joint rank 10 including normalization, visible through moment 5")
 a=H[:,1:4]+H[:,5:8]-H[:,13:16]
 v=detint(a[[2,8,9]])
 assert v and 3*H[8,13]-4*H[8,15]!=0
 print("Third spin, source rows Re 1, Re 4, Im 4, determinant",v)
 assert not H[:,12].any() and not (3*H[:,1]-4*H[:,3]).any()
 print("Opposite relative signs detected at Re 4")

if __name__=="__main__":
 if not __debug__: raise RuntimeError("Enable assertions")
 main()
