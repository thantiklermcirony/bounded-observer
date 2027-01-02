"""Terminal readout only. Disable all backend readout errors before using this channel."""
from pathlib import Path
import numpy as np
from qiskit import qasm3
from qiskit_aer import AerSimulator

def response(read_map,channels):
    """Return P[observed, true]. For pair k, wire k is high, 6+k low.
    read_map maps physical qubit numbers to classical bit indices (bit 0 is least significant).
    Each channel block has output rows and input columns. Independent across pairs.
    """
    assert set(read_map)=={0,1,2,3,6,7,8,9} and set(read_map.values())==set(range(8))
    assert len(channels)==4
    r=np.arange(256)
    out=np.ones((256,256))
    for k,C in enumerate(channels):
        assert C.shape==(4,4) and (C>=0).all() and abs(C.sum(axis=0)-1).max()<1e-12
        labels=2*((r>>read_map[k])&1)+((r>>read_map[k+6])&1)
        out*=C[labels[:,None],labels[None,:]]
    assert abs(out.sum(axis=0)-1).max()<1e-12
    return out

def apply_noise(counts,T,rng):
    """Sample once per shot by splitting each occupied bin with its channel column."""
    out=np.zeros(256,dtype=np.int64)
    for key,n in sorted(counts.items()):
        s=key.replace(' ','')
        assert len(s)==8 and set(s)<={'0','1'}
        out+=rng.multinomial(n,T[:,int(s,2)])
    assert out.sum()==sum(counts.values())
    return {f'{i:08b}':int(n) for i,n in enumerate(out) if n}

def distribution(counts):
    p=np.zeros(256)
    for s,n in counts.items():p[int(s,2)]+=n
    return p/p.sum()

def main():
    src=Path(__file__).resolve().parent.parent/'R577-Circuit-followup'/'qasm3_exports'
    if not src.is_dir():src=Path(__file__).resolve().parent/'qasm3_exports'
    files=sorted(src.glob('*.qasm'))
    assert len(files)==10
    z=np.arange(256)
    signed=(-1.)**sum(((z>>(2*k))&3)==3 for k in range(4))
    single=np.array([[.985,.015],[.015,.985]])
    C=(.98*np.eye(4)+.02*np.eye(4)[::-1])@np.kron(single,single)
    rng=np.random.default_rng(578)
    sim=AerSimulator(method="statevector",max_parallel_threads=1)
    for j,p in enumerate(files):
        qc=qasm3.loads(p.read_text(encoding='utf8'))
        mapping={qc.find_bit(i.qubits[0]).index:qc.find_bit(i.clbits[0]).index for i in qc.data if i.operation.name=='measure'}
        assert all(i.operation.name=='measure' for i in qc.data[-8:])
        assert np.array_equal(response(mapping,[np.eye(4)]*4),np.eye(256))
        assert np.array_equal(response(mapping,[np.eye(4)[::-1]]*4),np.eye(256)[::-1])
        # Flip one named wire only. Endianness and wrong-pair controls matter.
        F=np.eye(4)[[2,3,0,1]]
        for k in range(4):
            As=[F if i==k else np.eye(4) for i in range(4)]
            truth=z^(1<<mapping[k])
            assert np.array_equal(response(mapping,As).argmax(axis=0),truth)
            bad=mapping.copy()
            bad[k],bad[(k+1)%4]=bad[(k+1)%4],bad[k]
            assert np.all(response(bad,As).argmax(axis=0)!=truth)
        target=next(v for n,v in [('vacuum',.858458),('precursor',.620893),('peak',.513621)] if n in p.name)
        T=response(mapping,[C]*4)
        w=np.linalg.solve(T.T,signed)
        assert abs(w@T-signed).max()<2e-13
        clean=sim.run(qc,shots=65536,seed_simulator=578+j).result().get_counts()
        noisy=apply_noise(clean,T,rng)
        a,b=map(distribution,[clean,noisy])
        y=signed@a
        obs=signed@b
        corrected=w@b
        assert abs(y-target)<.02 and obs<y-.035 and abs(corrected-y)<.02
        print(p.stem,"%.5f %.5f %.5f"%(y,obs,corrected))
    print("Ten ideal Aer samples, explicit corruption, known-channel correction. No calibration estimation.")
if __name__=="__main__":main()
