"""Reproduce two archived QASM pairs with native Aer, raw memory. No device calls."""
from pathlib import Path
from collections import Counter
import sys,json,hashlib
from qiskit import qasm3
import qiskit,qiskit_aer
from qiskit_aer import AerSimulator
from paired import positive,analyse,read
base=Path(__file__).resolve().parent
circuits=base.parent/'R577-Circuit-followup'/'qasm3_exports'
if not circuits.is_dir():circuits=base/'qasm3_exports'
sim=AerSimulator(method='statevector',max_parallel_threads=1)
def sample(prefix,seed):
    N=2048
    block=16
    data={'protocol':'Bell-sign-1','source':'local-simulation','circuit_style':prefix,
          'qiskit':qiskit.__version__,'aer':qiskit_aer.__version__,
          'ordered_blocks':True,'preassigned_pairs':True,'all_shots_included':True,
          'total_pairs':N,'inputs':{},'blocks':[]}
    mem={}
    for arm,add in [('vacuum',0),('precursor',1)]:
        p=circuits/(prefix+'_'+arm+'_t060_lam1.qasm')
        qc=qasm3.loads(p.read_text(encoding='utf8'))
        data['inputs'][arm]={'filename':p.name,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'seed':seed+add}
        assert qc.num_clbits==8 and all(i.operation.name=='measure' for i in qc.data[-8:])
        mapping={qc.find_bit(i.clbits[0]).index:qc.find_bit(i.qubits[0]).index
                 for i in qc.data if i.operation.name=='measure'}
        assert all({mapping[2*k],mapping[2*k+1]}=={k,6+k} for k in range(4))
        mem[arm]=sim.run(qc,shots=N,seed_simulator=seed+add,memory=True).result().get_memory()
        assert len(mem[arm])==N
    for t in range(0,N,block):
        x,y=[mem[a][t:t+block] for a in ('vacuum','precursor')]
        data['blocks'].append({'index':1+t//block,'pairs':block,
            'vacuum':dict(Counter(x)),'precursor':dict(Counter(y)),
            'disagree':sum(positive(i)!=positive(j) for i,j in zip(x,y))})
    return data
for prefix,seed in [('ibm_heron',57901),('quantinuum',57903)]:
    data=sample(prefix,seed)
    for label,record in [('observations',data),('decision',analyse(data))]:
        p=base/(prefix+'_'+label+'.json')
        if '--create' in sys.argv:
            with p.open('x',encoding='utf8',newline='\n') as f:
                json.dump(record,f,indent=1,sort_keys=True)
                f.write('\n')
        assert read(p)==record,(prefix,label)
    summary=analyse(data)
    print(prefix,summary['source'],summary['pairs'],"pairs, raw mean difference",summary['raw_mean_difference'])
    print("First crossing at block boundary with disagreement count",summary['first_crossing_pairs'],
          "with only block histograms",summary['first_crossing_without_disagreements'])
    print("log10 endpoint with disagreements, blocks only, completely pooled:",
          summary['endpoint_log10_lower_bound'],summary['ordered_blocks_endpoint_log10_lower_bound'],
          summary['pooled_endpoint_log10_lower_bound'])
