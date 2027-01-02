"""Ideal fresh-setting example, precomputed assignments and stateless local simulation."""
from pathlib import Path
import sys,json,hashlib
from qiskit import qasm3
import qiskit,qiskit_aer
from qiskit_aer import AerSimulator
from paired import read
base=Path(__file__).resolve().parent
circuits=base.parent/'R577-Circuit-followup'/'qasm3_exports'
if not circuits.is_dir():circuits=base/'qasm3_exports'
sim=AerSimulator(method='statevector',max_parallel_threads=1)
def sample(prefix,seed):
    import random
    rng=random.Random(seed+100)
    choices=[('vacuum','precursor')[rng.getrandbits(1)] for _ in range(1024)]
    data={'protocol':'Fresh-sign-1','source':'local-simulation','circuit_style':prefix,
          'qiskit':qiskit.__version__,'aer':qiskit_aer.__version__,
          'fresh_fair_assignment':True,'all_attempts':True,'assignment_seed':seed+100,
          'total_attempts':len(choices),'inputs':{},'attempts':[]}
    mem={}
    for arm,add in [('vacuum',0),('precursor',1)]:
        N=choices.count(arm)
        p=circuits/(prefix+'_'+arm+'_t060_lam1.qasm')
        qc=qasm3.loads(p.read_text(encoding='utf8'))
        data['inputs'][arm]={'filename':p.name,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'seed':seed+add}
        assert qc.num_clbits==8 and all(i.operation.name=='measure' for i in qc.data[-8:])
        mapping={qc.find_bit(i.clbits[0]).index:qc.find_bit(i.qubits[0]).index
                 for i in qc.data if i.operation.name=='measure'}
        assert all({mapping[2*k],mapping[2*k+1]}=={k,6+k} for k in range(4))
        mem[arm]=sim.run(qc,shots=N,seed_simulator=seed+add,memory=True).result().get_memory()
        assert len(mem[arm])==N
    stream={a:iter(m) for a,m in mem.items()}
    for i,arm in enumerate(choices,1):
        data['attempts'].append({'index':i,'arm':arm,'bits':next(stream[arm])})
    return data
from fresh import report
for prefix,seed in [('ibm_heron',57951),('quantinuum',57953)]:
    data=sample(prefix,seed)
    for label,record in [('fresh',data),('fresh_result',report(data))]:
        p=base/(prefix+'_'+label+'.json')
        if '--create' in sys.argv:
            with p.open('x',encoding='utf8',newline='\n') as f:
                json.dump(record,f,indent=1,sort_keys=True)
                f.write('\n')
        assert read(p)==record,(prefix,label)
    print(prefix,report(data))
