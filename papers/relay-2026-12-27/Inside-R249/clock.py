"""Check the moment identities on finite matrices, then compare launch rules."""
import numpy as np
from scipy.sparse import diags
from scipy.sparse.linalg import expm_multiply
def line(L,kind):
    M=4*L
    s=L**(-1/3)
    g=np.ones(M)
    if kind=='tuned':g[0]=s;g[1]=np.sqrt(s)
    elif kind=='fixed':g[:2]=[4/25,2/5]
    H=diags([g,g],[-1,1],shape=(M+1,M+1),format='csr')
    return H
def comm(A,B):return A@B-B@A
def worst(A):return 0 if A.nnz==0 else max(abs(A.data))
for L in [8,13,16,27,32,42,64]:
    M=4*L
    s=L**(-1/3)
    H=line(L,'tuned')
    X=diags(np.arange(M+1,dtype=float),0,format='csr')
    I=diags(np.ones(M+1),0,format='csr')
    a=np.zeros(M+1);a[0:3]=[s**2,s-s**2,1-s];a[-1]=-1
    b=np.zeros(M+1);b[:3]=[-(8-4*s**2),-8*(1-s),4*(1-s)]
    b[-1]=-4*(M+1)
    assert worst(-comm(H,comm(H,X))-2*diags(a,0))<1e-9
    assert worst(-comm(H,comm(H,X@X))-8*I+2*(H@H)-diags(b,0))<1e-9
print("First two moment identities checked at seven path lengths, including the far end.")
print("L, sample time, occupancy beyond write for uniform, fixed, size-dependent clock")
for L in [64,128,256,512,1024,2048]:
    t=L/2+3*np.sqrt(L)
    v=np.zeros(4*L+1);v[0]=1
    row=[]
    for mode in ['uniform','fixed','tuned']:
        f=expm_multiply(-1j*t*line(L,mode),v,traceA=0)
        assert abs(np.linalg.norm(f)-1)<3e-9
        row.append(float(np.linalg.norm(f[L:])**2))
    print(L,round(float(t),3)," ".join(f"{p:.6f}" for p in row))
# Independent continuous-time evaluation at the certificate endpoints.
L=577
v=np.zeros(4*L+1);v[0]=1
for t in [300,336,400,577]:
    f=expm_multiply(-1j*t*line(L,'fixed'),v,traceA=0)
    p=float(np.linalg.norm(f[L:])**2)
    print("Certificate clock at",t,"beyond write %.9f"%p)
    if t>=336:assert p>=.998741802
