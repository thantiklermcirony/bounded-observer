"""R281. One repeated collision on an unsplit energy bank.
Full six-mode Fock implementation. Occupation basis left-to-right in
A0,A1,B0,B1,low,high order, bit i names mode i. No body simulation.
"""
import numpy as np
from math import sqrt,pi,cos,sin
from steer import close,adj,conditional,cn

def create(i):
    M=np.zeros((64,64),complex)
    for s in range(64):
        if not (s>>i)&1:M[s+(1<<i),s]=(-1)**((s%(1<<i)).bit_count())
    return M
C=[create(j) for j in range(6)]
E=np.array([sum(e*((s>>j)&1) for j,e in enumerate([1,1,3,3,1,3])) for s in range(64)])
vac=np.eye(64,dtype=complex)[:,0]
eye=np.eye(64,dtype=complex)
def swap(a,b):
    # Reflection of the antisymmetric one-particle orbital, lifted to Fock space.
    minus=(C[a]-C[b])/sqrt(2)
    return eye-2*minus@adj(minus)
def pulse(t,H):
    # H acts in the one-low-one-high subspace. Its second-quantized
    # expression is quartic, including on unused higher-occupation sectors.
    pairs=[C[i]@C[j] for i in [t,4] for j in [2+t,5]]
    G=sum(H[i,j]*p@adj(q) for i,p in enumerate(pairs) for j,q in enumerate(pairs))
    close(G,adj(G))
    d,V=np.linalg.eigh(G)
    U=(V*np.exp(-1j*d))@adj(V)@swap(t,4)@swap(2+t,5)
    close(adj(U)@U,eye)
    close((E[:,None]-E)*U,0)
    close(U@C[4]@vac,C[t]@vac)
    close(U@C[5]@vac,C[t+2]@vac)
    return U

def run_pair(H):
    y=pulse(0,H)@C[4]@C[5]@vac
    v=pulse(1,H)@y
    B=np.column_stack([C[i]@C[j]@vac for i in (0,4) for j in (2,5)])
    a,b,c,d=adj(B)@y
    close(B@np.array([a,b,c,d]),y)
    indices=[(1<<i)+(1<<j) for i in (0,1) for j in (2,3)]
    m=v[indices]
    close(m,np.array([a,b,c,d*a]))
    p=np.vdot(m,m).real
    close(p,1-abs(d)**2*(1-abs(a)**2))
    close(abs(v[48])**2,abs(d)**4)
    # Count every individual occupation outcome, without the analytical table.
    from twice import counts
    hist=np.zeros((4,4))
    for j,amp in enumerate(v):
        category=lambda i:3-((j>>i)&1)*2-((j>>(i+2))&1)
        hist[category(0),category(1)]+=abs(amp)**2
    close(hist,counts(np.array([a,b,c,d]),1.,1.))
    return p,m

def free_group(U):
    # Each type has one particle, represented on output plus bank.
    # Passive U and V give the tensor product map in low-high order.
    return np.kron(*U)

def gate(x,y,theta):
    z=np.kron(x,y)
    return np.eye(4)+(np.exp(1j*theta)-1)*np.outer(z,z.conj())
def discrete():
    zero=np.array([1.,0.]);plus=np.array([1.,1.])/sqrt(2)
    minus=np.array([1.,-1.])/sqrt(2)
    # Starting after the one-body swaps. First split the high orbital
    # conditional on low in the outlet, then flip low conditional on high out.
    A=gate(zero,plus,pi/2)
    B=gate(minus,zero,pi)
    w=B@A@np.kron(zero,zero)
    close(abs(w),np.array([0,1,1,0])/sqrt(2))
    close(conditional(w),1)
    print("Two product phase pulses attained Bell output with fixed one-body swaps.")

def main():
    print('Action/pi    pass       paired early     split     concurrence')
    for j in range(13):
        theta=pi*j/24
        H=np.zeros((4,4),complex)
        H[0,1:3]=theta/sqrt(2)
        H[1:3,0]=theta/sqrt(2)
        p,m=run_pair(H)
        close(p,1)
        close(m,np.array([cos(theta),-1j*sin(theta)/sqrt(2),-1j*sin(theta)/sqrt(2),0]))
        close(np.linalg.norm(H,2),theta)
        close(conditional(m),sin(theta)**2)
        if j%3==0:print(f'{theta/pi:.5f}   {p:.6f}     {abs(m[0])**2:.6f}   {np.sum(abs(m[1:3])**2):.6f}     {conditional(m):.6f}')
    rng=np.random.default_rng(28103)
    for j in range(24):
        H=cn(rng,4,4)
        run_pair((H+adj(H))/2)
    for j in range(100):
        z=cn(rng,3);z/=np.linalg.norm(z)
        z*=np.exp(-1j*np.angle(z[0]))
        cost=np.arccos(np.clip(z[0].real,0,1))
        assert conditional(np.r_[z,0])<=sin(cost)**2+1e-12
    print("13 fixed-angle and 24 arbitrary Hermitian interactions in 64 dimensions. 100 endpoint bounds.")
    discrete()
if __name__=='__main__':main()
