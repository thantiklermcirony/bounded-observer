"""Examples for Reader.md. Exact finite cases and a one-spin calculation."""
from itertools import product,permutations
import numpy as np

def permutation_return():
    pairs=0
    for n in range(1,5):
        ps=list(permutations(range(n)))
        for a,b in product(ps,repeat=2):
            f=tuple(b[a[q]] for q in range(n))
            for u,v in product(range(n),repeat=2):
                x,y=f[u],f[v]
                for t in range(1,13):
                    if (x,y)==(u,v):break
                    x,y=f[x],f[y]
                assert (x,y)==(u,v)
                pairs+=1
    print("Two-update periods, permutation state pairs checked:",pairs)

def delays():
    assert len({(bit,held) for held,bit in product(range(2),repeat=2)})==4
    for word in product(range(2),repeat=8):
        q=0
        out=[]
        for bit in word:
            q,read=bit,q
            out.append(read)
        assert out==[0,*word[:-1]]
        assert [*out[1:],q]==list(word)
    # A parity reader is reversible for each input but fails fading.
    q,r=0,1
    for bit in (0,1,1,0)*10:
        q,r=q^bit,r^bit
        assert q!=r
    print("256 binary streams. Swap exports the old bit and realizes the delay.")
    print("Parity preserves the old difference through all 40 updates.")

def spin():
    x=np.array([[0.,1.],[1.,0.]])
    z=np.diag([1.,-1.])
    blank=np.diag([1.,0.])
    a=blank.copy()
    b=np.eye(2)-a
    u=(np.eye(2)-1j*x)/np.sqrt(2.)
    vals=[]
    for _ in range(5):
        vals.append(np.trace(z@(a-b)).real)
        a=u@a@u.conj().T
        b=u@b@u.conj().T
    assert np.allclose(vals,[2,0,-2,0,2])
    swap=np.eye(4)[[0,2,1,3]]
    delta=swap@np.kron(z,blank)@swap.T
    post=delta.reshape(2,2,2,2)
    assert np.array_equal(np.trace(post,axis1=1,axis2=3),np.zeros_like(z))
    assert np.array_equal(np.trace(post,axis1=0,axis2=2),z)
    print("Spin reading differences",*(round(v) for v in vals))
    print("After the swap the retained difference vanishes and the exported one is unchanged.")

if __name__=='__main__':
    if not __debug__:raise SystemExit("Enable assertions.")
    permutation_return()
    delays()
    spin()
