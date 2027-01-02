"""One-port receiver. Local CPU Aer, exact statevectors and NumPy.
No network, shots statistics or external inputs. Run with Python -B.
"""
from itertools import product
from importlib.metadata import version
from math import pi, sqrt, comb
import numpy as np
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

sim = AerSimulator(method="statevector", device="CPU", max_parallel_threads=1)
tol = 2e-10

def compiled(circuits):
    gates = transpile(circuits, optimization_level=2, basis_gates=["u", "cx"],
                      seed_transpiler=592, num_processes=1, qubits_initially_zero=False)
    # A prefix is embedded into a larger circuit with fixed port identities.
    # Level 2 can represent a SWAP solely by the output layout. Materialize
    # any such permutation before attaching the next arrival.
    count = 0
    for c in gates:
        if c.layout is None:
            continue
        assert c.layout.initial_index_layout()==list(range(c.num_qubits))
        loc = list(c.layout.final_index_layout())
        for i in range(c.num_qubits):
            if i!=loc[i]:
                j,other = loc[i],loc.index(i)
                c.cx(i,j)
                c.cx(j,i)
                c.cx(i,j)
                loc[i],loc[other] = i,j
                count += 1
        assert loc==list(range(c.num_qubits))
    print("Embedded gates:",len(gates),"output swaps restored:",count)
    return gates

def matrix(t, phase):
    c, s = sqrt(t/(t+1)), 1/sqrt(t+1)
    return np.array([[phase*c, s], [-phase*s, c]])

def replay(circuits):
    r = sim.run(circuits, shots=1, seed_simulator=592).result()
    assert r.success
    return r

def check_rail():
    # One qubit per mode, restricted here to exactly one excitation.
    settings, gates = [], []
    for n in range(4,9):
        for delta in [0., .217]+[2*pi/j for j in range(2,n+1)]:
            omega = 2*pi*(n-1)/n
            settings.append((n,omega,delta))
            for t in range(n):
                U = np.eye(4,dtype=complex)
                U[1:3,1:3] = matrix(t,np.exp(1j*(omega-delta)))
                gate = QuantumCircuit(2)
                gate.unitary(U,[0,1])
                gates.append(gate)
    stream = iter(compiled(gates))
    jobs = []
    for n,omega,_ in settings:
        z = np.zeros(2**(n+1), complex)
        z[2**np.arange(1,n+1)] = np.exp(1j*omega*np.arange(n))/sqrt(n)
        c = QuantumCircuit(n+1)
        # A vacuum component in this one-particle transfer calibration
        # cancels arbitrary circuit-wide phases of the compiled prefixes.
        z[0] = 1
        c.set_statevector(z/sqrt(2))
        for t in range(n):
            c.compose(next(stream),[0,t+1],inplace=True)
            c.save_statevector(label=str(t+1))
        jobs.append(c)
    r = replay(jobs)
    checks = zeros = 0
    for i,(n,omega,d) in enumerate(settings):
        # Independent direct geometric sum, no recursion.
        for k in range(1,n+1):
            z = np.asarray(r.data(i)[str(k)])
            assert abs(abs(z[0])**2-.5)<tol
            z = z/z[0]
            z[0] = 0
            target = np.exp(1j*(omega-d)*(k-1))*np.exp(1j*d*np.arange(k)).sum()/sqrt(n*k)
            assert abs(z[1]-target)<tol and abs(np.linalg.norm(z)-1)<tol
            assert abs(np.linalg.norm(z[2**np.arange(n+1)])-1)<tol
            if d==0.:
                assert np.linalg.norm(z[2**np.arange(1,k+1)])<tol
            if k>1 and d==2*pi/k:
                assert abs(z[1])<tol
                zeros += 1
            checks += 1
    print("One excitation, N=4..8:",checks,"prefix amplitudes,",zeros,
          "first zeros, and matched outgoing vacuum verified")

# Independent first-quantized Aer test. Each particle has a four-qubit
# register labelled (rail, slot). Slot 0 is the stationary memory, slots
# 1..4 are the passing bins, and 5..7 are unpopulated padding.
N = 4
tones = ((0,1),(2,3))  # q,p and s,r, in multiples of 2*pi/N

def step(t):
    c = QuantumCircuit(12)
    for offset,group in [(0,0),(4,1),(8,1)]:
        U = np.eye(16,dtype=complex)
        for a,w in enumerate(tones[group]):
            ii = [8*a,8*a+t+1]
            U[np.ix_(ii,ii)] = matrix(t,np.exp(2j*pi*w/N))
        c.unitary(U,list(range(offset,offset+4)))
    return c

def incoming(pair,i):
    z = np.zeros(16,complex)
    z[8*i+1:8*i+1+N] = np.exp(2j*pi*tones[pair][i]*np.arange(N)/N)/sqrt(N)
    return z

def encoded(sign,alpha,beta, basis=None):
    if basis is None:
        basis = [incoming(pair,i) for pair,i in product(range(2),repeat=2)]
    q,p,s,r = basis
    refs = [np.kron(s,s),(np.kron(s,r)+np.kron(r,s))/sqrt(2),np.kron(r,r)]
    z = np.zeros(len(q)**3,complex)
    for i,j,a in [(0,1,1),(1,0,1j*sign),(0,2,-1j),(1,1,sign)]:
        z += .5*a*np.exp(1j*(alpha*i+beta*j))*np.kron(refs[j],(q,p)[i])
    assert abs(np.linalg.norm(z)-1)<tol
    return z

def reduced(z,slots=8):
    # Map the symmetric pair to the physical Fock basis, tracing slots
    # other than the stationary memory. The two ways to retain exactly
    # one reference have equal weight and must both be included.
    x = z.reshape((2*slots,)*3).transpose(2,1,0)
    assert np.linalg.norm(x-x.swapaxes(1,2))<tol
    keep = [0,slots]
    gone = [i for i in range(2*slots) if i not in keep]
    blocks = {}
    for mask in product([0,1],repeat=3):
        a,b = mask[0],sum(mask[1:])
        y = x[np.ix_(*(keep if flag else gone for flag in mask))]
        order = sorted(range(3), key=lambda j:-mask[j])
        y = y.transpose(order).reshape(2**(a+b),-1)
        if b==2:
            B = np.array([[1.,0,0,0],[0,1/sqrt(2),1/sqrt(2),0],[0,0,0,1]])
            y = np.kron(np.eye(a+1),B)@y
        blocks[a,b] = blocks.get((a,b),0) + y@y.conj().T
    assert abs(sum(m.trace() for m in blocks.values())-1)<tol
    return blocks

def readout(a,b):
    y = np.zeros(((a+1)*(b+1),)*2,complex)
    if a:
        for h in range(1,b+1):
            i,j = h,b+h
            y[i,j], y[j,i] = -1j,1j
    return y

def bound(f):
    return .5+.5*f*(f*f+sqrt(2)*f*(1-f))

def asymmetric():
    # Independent 64-amplitude NumPy test. Each rail is split into a
    # retained and a lost mode, with no receiver recursion or Aer calls.
    n,k = 7,5
    total = 0
    for d in product((0., .12, -.37, 2*pi/k),repeat=4):
        l = np.exp(-1j*np.outer(d,np.arange(k))).sum(axis=1)/sqrt(n*k)
        basis = []
        for j,z in enumerate(l):  # q,p,s,r
            w = np.zeros(4,complex)
            w[(j%2)*2:(j%2)*2+2] = z, sqrt(1-abs(z)**2)
            basis.append(w)
        diff = {}
        for sign,alpha in product((1,-1),(0.,pi)):
            blocks = reduced(encoded(sign,alpha,alpha,basis),slots=2)
            for key,b in blocks.items():
                diff[key] = diff.get(key,0)+.5*sign*b
        vs,vr = abs(l[2:])**2
        avg = (vs+vr)/2
        factor = l[1]*l[0].conj()*l[2]*l[3].conj()
        for key,m in diff.items():
            weight = {(1,2):avg,(1,1):sqrt(2)*(1-avg)}.get(key,0.)
            assert abs(.5*np.sum(abs(np.linalg.eigvalsh(m)))-weight*abs(factor))<tol
            assert abs(.5*np.trace(readout(*key)@m)-weight*factor.real)<tol
        total += 1
    print("NumPy unequal detunings:",total,"sector spectra and fixed relative-Y checks")

def three_quanta():
    steps = compiled([step(t) for t in range(N)])
    settings = list(product((1,-1),range(4),range(4)))
    jobs = []
    for sign,u,v in settings:
        c = QuantumCircuit(12)
        c.set_statevector(encoded(sign,.173+u*pi/2,.173+v*pi/2))
        for i,g in enumerate(steps):
            c.compose(g,inplace=True)
            c.save_statevector(label=str(i+1))
        jobs.append(c)
    r = replay(jobs)
    print("Three quanta, N=4, 12 qubits,",len(jobs),"input states, 4 prefixes each")
    print(" k       f      optimal     relative-Y   independent")
    for k in range(1,N+1):
        f = k/N
        results = [reduced(np.asarray(r.data(i)[str(k)])) for i in range(len(jobs))]
        hits = []
        for (sign,u,v),blocks in zip(settings,results):
            h = .5
            for (a,b),m in blocks.items():
                prob = (f if a else 1-f)*comb(2,b)*f**b*(1-f)**(2-b)
                assert abs(m.trace()-prob)<tol
                if (a,b)==(1,1):
                    assert abs(m[1,1]+m[2,2]-.75*prob)<tol
                h += .5*sign*np.trace(readout(a,b)@m).real
            if u==v:
                assert abs(h-bound(f))<tol
                hits.append(h)
        best = []
        support = 0
        for independent in (False,True):
            d = 0.
            for (a,b) in results[0]:
                def mean(sign):
                    return np.mean([M[a,b] for (s,u,v),M in zip(settings,results)
                                    if s==sign and (u==v or independent)],axis=0)
                plus,minus = mean(1),mean(-1)
                if not independent:
                    support += np.count_nonzero(np.linalg.eigvalsh((plus+minus)/2)>tol)
                spec = np.linalg.eigvalsh(plus-minus)
                dist = .5*np.sum(np.abs(spec))
                prob = (f if a else 1-f)*comb(2,b)*f**b*(1-f)**(2-b)
                expected = 0 if independent else a*prob*[0,1/sqrt(2),1][b]
                assert abs(dist-expected)<tol
                d += dist
            best.append(.5+.5*d)
        assert abs(best[0]-bound(f))<tol and abs(best[1]-.5)<tol
        assert support==(16 if k<N else 4)
        print(f" {k}     {f:.2f}   {best[0]:.9f}  {np.mean(hits):.9f}  {best[1]:.9f}")
    print("All count probabilities, sector distances and common-shift readouts passed")
    print("Sign-averaged common-twirl memory ranks: 16, 16, 16, 4")

if __name__=="__main__":
    print("Local CPU Aer, Qiskit",version("qiskit"),"Aer",version("qiskit-aer"),
          "NumPy",version("numpy"),"optimization level 2, tolerance",tol)
    check_rail()
    three_quanta()
    asymmetric()

