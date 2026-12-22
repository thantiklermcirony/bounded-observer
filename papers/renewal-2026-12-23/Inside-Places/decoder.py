"""Check the specified four-qubit test circuit with label-independent gates."""
from optimal import *
I=np.eye(16,dtype=complex)
def perm(fn):
    ids=[fn(k&1,(k>>1)&1,(k>>2)&1,k>>3) for k in range(16)]
    assert sorted(ids)==list(range(16))
    return I[:,ids]
def had(k):
    return np.array([[(x&~(1<<k))==(y&~(1<<k)) for y in range(16)] for x in range(16)])*np.array(
        [[(-1.)**((x&y)>>k&1) for y in range(16)] for x in range(16)])/sqrt(2)
def wbits(j):
    return ((j>>1)&1)+2*(j>>3)
xor=perm(lambda h,v,z,w:h+2*(h^v)+4*z+8*w)
diff=np.zeros(16)
diff[[2,8,10]]=1/sqrt(3)
diff[0]=-1
diff/=norm(diff)
reflect=I-2*np.outer(diff,diff)
phase=np.diag([-1j if i&1 else 1 for i in range(16)])
clear=perm(lambda h,v,z,w:(h^(v|w))+2*v+4*z+8*w)
decoder=had(3)@had(1)@clear@phase@reflect@had(0)@xor
assert norm(decoder.conj().T@decoder-I)<1e-12
v=np.zeros(16);v[[2,8,10,1,11,9]]=1/sqrt(6)
reference=np.zeros(16);reference[[0,12,3,15]]=np.array([2,1,1,2])/sqrt(10)
product_in=np.ones(16)/4.
read_X=had(0)@had(1)@had(2)@had(3)
for k,r in enumerate([0,pi/6,pi/3,pi/2]):
    omega=None
    rates=[]
    for s,L in enumerate(masks(2)):
        ph=np.array([np.exp(1j*r*char(L,x)) for x in range(16)])
        reply=reference*ph
        if omega is None:omega=reply
        assert norm(omega-reply)<1e-12
        out=abs(decoder@(v*ph))**2
        assert sum(out[j] for j in range(16) if j&5)<1e-12
        choice=sum(out[j] for j in range(16) if wbits(j)==s)
        local=abs(read_X@(product_in*ph))**2
        assert abs(local[0]-(cos(r)**2))<1e-12 and abs(local[L]-sin(r)**2)<1e-12
        assert abs(choice-cos(pi/3-r)**2)<1e-12
        rates.append([.25,local[L]+local[0]/4,choice])
    print('r=%.4f   passive %.4f    product %.4f   joint %.4f'%(r,*np.mean(rates,axis=0)))
print('Four masks x four angles passed, including phase and flag checks.')
