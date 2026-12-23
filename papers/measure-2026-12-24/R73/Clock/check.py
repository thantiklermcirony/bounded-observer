"""Finite positive clocks. Arb bounds for the full circuit and a small autonomous example."""
from flint import arb as A, ctx
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import expm_multiply

ctx.prec = 200
pi = A.pi()
one = A(1)
M = 2**520
V = 64*M*4096**2
N = 2**26
G = pi*10**6*(N-1)/16384
tol = one/8192
w = one/2048

def calendar():
    # Every entry specifies all gates at that nominal phase.
    # Site i hosts its own on-site gates and the link to i+1 (mod 64).
    layers = []
    def layer(time, kind, owners):
        layers.append((time, kind, tuple(owners)))
    layer(one/128, 'prepare', (0, 8))
    for n in range(17):
        t = one/64+(one+one*n/64).log()
        if n in (8, 16):
            layer(t, 'sense', (16-n,))
        layer(t+one/512, 'link', range(64))
        if n < 16:
            for j, name in enumerate(['radial1','angle','radial2'], 2):
                layer(t+one*j/512, name, range(64))
    layer(t+one*2/512, 'write', (8, 0))
    for j in range(8):
        layer(t+one*(3+j)/512, 'swap', (8-j,))
    layer(t+one*11/512, 'compare', (0,))
    assert len(layers)==78 and sum(len(own) for _,_,own in layers)==4175
    # Gaps under independent offsets and local rate errors.
    R = w+2*tol
    prev = -one
    route = list(range(9))
    count = np.zeros(64, dtype=int)
    for time,kind,owners in layers:
        assert time-R > prev+R and time-R>0 and time+R<one*9/32
        assert time-prev > one/512-one/(2**150)  # rounded endpoints use the analytic gap
        assert time+R<A('.260986')
        assert time+1-R>one*7/8 and time-1+R<0
        prev = time
        for site in owners:
            count[site]+=1
        if kind=='swap':
            j, = owners
            route[j], route[j-1] = route[j-1], route[j]
    assert route[0]==8 and count.max()==69
    assert one*13/16*(1+one/2**136)<one*7/8
    print('64 site clocks, 78 ordered layers, 4175 local actions, %d maximum per clock.'%count.max())
    print('8 swaps deliver the copied word at site 0. Comparison finishes by %.8f (upper rounded).'%
          (np.ceil(float(prev+R)*1e8)/1e8))

    split = [time+j*one/2048 for time,kind,owners in layers
             for j in ((0,) if kind=='compare' else (-1,1))]
    assert len(split)==155 and split[0]>R/2 and split[-1]+R/2<one*9/32
    assert all(x+R<y for x,y in zip(split,split[1:]))
    print('Helper program: 155 layers, 8349 actions including the unsplit comparison.')

def risk():
    # Same two-station bound as R72 Limit/Two, conservatively retaining its full control term.
    sig = one*10**15/(2**260)
    field = 4160*2*M*10**20*A(60).sqrt()*sig**3
    meter = 4*G*sig
    control = 13*2*pi/2**136
    tail = A(N).sqrt()/((N//8)*(pi*A('.02')/16384).sin())**8
    base = 2*tail+field+meter+control
    assert base < A('1.8e-8')
    print('R72 reference bad amplitude bound',base.str(12))
    for style,q,adj,total in [('folded',68,46,4175*2*pi),
                              ('original',586,562,4160*M+8*G+13*2*pi),
                              ('helper',72,46,8349*pi)]:
        D = 2**q
        e = one/2**adj
        loc = pi/(4*(D+1))
        a,b = (tol/2,w/2) if style=='helper' else (tol,w)
        clk = (1+a)*(1+e)*total*loc/b**2
        bias = total*e
        joint = (base+clk+bias)**2
        assert clk<A('5e-10') and bias<A('1e-9') and joint<A('4e-16')
        # Initial pulse expectation <= clk because all ideal pulses vanish here.
        lower = 64*(1-a)*pi*(D-1)/V
        upper = (64*(1+a)*pi*(D-1)+clk)/V
        # Free product clocks have independent number variances. At launch
        # the standard deviation of the interaction is <= its state norm.
        assert D%8==0 and one*D/(32*(D+1))>one/64
        sd_low = (16*pi*(1-tol)*D/32-clk)/V
        sd_high = (8*pi*(1+tol)*(D-1)+clk)/V
        if style=='folded':
            assert upper<A('1.62e-143') and sd_high<A('2.02e-144')
            assert joint<A('3.4e-16')
        elif style=='helper':
            assert upper<A('2.58e-142') and sd_high<A('3.23e-143')
            assert joint<A('3.32e-16')
        else:
            assert lower>A('1.38e13') and upper<A('1.39e13')
            assert sd_low>A('1.07e11') and joint<A('3.57e-16')
        print('%s D=2^%d, coefficient mismatch <= 2^-%d'%(style,q,adj))
        print('  clock amplitude',clk.str(11),'bias amplitude',bias.str(11),
              'joint probability bound',joint.str(11))
        print('  Initial mean program energy / V in',lower.union(upper).str(10))
        print('  Standard deviation / V between',sd_low.str(8),'and',sd_high.str(8))
    # Two relative phase preparations on just one clock, one flag query.
    a = (1-tol/w)**2/2
    assert (a-one*9/32).is_zero()
    gap = (pi*(1-a)/2).sin()**2-(pi*a/2).sin()**2
    needed = (gap-2*A('1e-8'))/(2*pi*tol)
    assert 827<needed and needed<828 and gap>A('.63439')
    print('Ideal flag probability gap',gap.str(11),'forces D-1 >=',needed.str(11))
    print('At least 829 levels for this additional timing test.')

def toy(D, reverse):
    # Two clocks, two data qubits. One static Hamiltonian, with no time stepping of its couplings.
    n = np.arange(D)
    packet = np.sqrt(2/(D+1))*np.sin(np.pi*(n+1)/(D+1))
    assert abs(packet[1:]@packet[:-1]-np.cos(np.pi/(D+1))) < 5e-15
    phase_center = (.625, .25) if reverse else (.25, .625)
    def pulse(c):
        diff = n[:,None]-n[None,:]
        F = np.exp(-2j*np.pi*diff*c)*np.sinc(diff/8.)**2
        assert np.linalg.eigvalsh(F).min()>-1e-12
        return sp.csr_matrix(F)
    def kron(*parts):
        out = parts[0]
        for z in parts[1:]:
            out = sp.kron(out,z,format='csr')
        return out
    I = sp.eye(D)
    I4 = sp.eye(4)
    X = np.eye(4)[[2,3,0,1]]
    S = np.eye(4)[[0,2,1,3]]
    free = sp.diags(2*np.pi*n)
    H = kron(free,I,I4)+kron(I,free,I4)
    H = H+kron(pulse(phase_center[0]),I,np.pi/2*(I4-X))
    H = H+kron(I,pulse(phase_center[1]),np.pi/2*(I4-S))
    x = np.kron(np.kron(packet,packet),[1.,0.,0.,0.])
    assert sp.linalg.norm(H-H.getH())<1e-10
    evolved = expm_multiply(-.875j*H,x).reshape(D,D,4)
    probs = np.sum(abs(evolved)**2,axis=(0,1))
    assert abs(probs.sum()-1)<1e-10
    return probs[1]

def helper():
    # Every helper gate has the same involution form, including for entangled data.
    Z = np.zeros((8,8),complex)
    I = np.eye(8)
    X = np.block([[Z,I],[I,Z]])
    v = np.arange(8)
    U = np.exp(2j*np.pi*np.outer(v,v)/8)/np.sqrt(8)
    W = np.block([[Z,U],[U.conj().T,Z]])
    for J in (X,W):
        assert np.linalg.norm(J-J.conj().T)<1e-13
        assert np.linalg.norm(J@J-np.eye(16))<1e-13
        assert np.linalg.eigvalsh(np.pi/2*(np.eye(16)-J)).min()>-1e-13
    assert np.linalg.norm(W@X-np.block([[U,Z],[Z,U.conj().T]]))<1e-13

def main():
    calendar()
    helper()
    risk()
    np.random.seed(73)
    print('Toy static two-clock Hamiltonian, probability of |01> (floating point).')
    for d in (8,16,32):
        good,bad = toy(d,False), toy(d,True)
        print('D=%d. flip then swap %.8f; reversed order %.8f'%(d,good,bad))
    assert good>.99 and bad<.01

if __name__=='__main__':
    main()
