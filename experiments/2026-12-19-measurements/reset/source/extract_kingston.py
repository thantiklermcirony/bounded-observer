"""IBM Kingston control data from Máté Róbert, doi:10.5281/zenodo.24350658.
Pass the released zip as argument. Do not run upstream code or pickle loaders."""
from pathlib import Path
from zipfile import ZipFile
from hashlib import sha256
import json,io,sys
import numpy as np
from extract_cao import counts,write
def centre(z):
    return np.median(z.real,axis=0)+1j*np.median(z.imag,axis=0)
def extract(path):
    if sha256(path.read_bytes()).hexdigest()!='fde82ffdcb35c9461aafb53cbf54f65bda9e27662bd6b933fb5753951b9e8cd9':raise ValueError('Unexpected archive hash')
    rows=[];jobs=set();sources=[];checksums=set()
    with ZipFile(path) as z:
        root=next(name.split('/')[0] for name in z.namelist() if name.endswith('/scripts/zero_iq_memory.py'))
        for c,folder in enumerate(('zero_iq/20261107T073452Z','zero_iq_energy_matched/20261107T075634Z')):
            prefix=root+'/measurement_raw/'+folder+'/'
            md=json.loads(z.read(prefix+'campaign.json'))
            if md['dry_run'] is not False or md['backend']!='ibm_kingston' or md['physical_qubits']!=[48,49,50] or md['shots']!=1024 or md['pairs']!=40:raise ValueError(md)
            for j in range(40):
                base=prefix+f'pair{j:03}'
                src=json.loads(z.read(base+'.json'))
                jid=src['B']['job_id']
                payload=z.read(base+'.npz')
                digest=sha256(payload).hexdigest()
                if jid in jobs or digest in checksums or src['pair']!=j:raise ValueError('Duplicate or incorrect job')
                jobs.add(jid);checksums.add(digest)
                with np.load(io.BytesIO(payload),allow_pickle=False) as d:
                    a={key:d[key].astype('complex128') for key in d.files if key.startswith('B__')}
                if any(v.shape!=(1024,3) or not np.isfinite(v).all() for v in a.values()):raise ValueError(base)
                low,high=[centre(a['B__cal'+str(k)+'__c']) for k in range(2)]
                if np.any(high==low):raise ValueError('Invalid calibration')
                def project(key):return ((a['B__'+key]-low)/(high-low)).real
                cal_error=(np.count_nonzero(project('cal0__c')>.5,axis=0)+np.count_nonzero(project('cal1__c')<=.5,axis=0))/2048
                sources.append([c,j,base.split('/')[-1]+'.npz',digest,*cal_error])
                h=np.repeat([0,1],1024)
                m,y=[np.concatenate([project(f'ctrl_u{k}__c{p}') for k in [0,1]],axis=0) for p in (1,2)]
                for cut in (.5,.45,.55):
                    for ix,q in enumerate(md['physical_qubits']):
                        rows.append([c,j,cut,q,*counts(h,m[:,ix]>cut,y[:,ix]>cut)])
    if len(jobs)!=80 or len(rows)!=720:raise ValueError('Coverage')
    write('kingston_counts.csv','campaign job cut qubit n00 n01 n10 n11 y00 y01 y10 y11'.split(),rows)
    write('kingston_sources.csv','campaign job source sha256 calibration_error48 calibration_error49 calibration_error50'.split(),sources)
if __name__=='__main__':extract(Path(sys.argv[1]))
