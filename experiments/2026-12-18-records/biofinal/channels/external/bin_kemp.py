"""Produce a compact five-cell table of negative current averages, in pA."""
from pathlib import Path
import hashlib, sys
import numpy as np
import pandas as pd
HERE=Path(__file__).resolve().parent
def run(p):
    assert hashlib.sha256(p.read_bytes()).hexdigest()==(HERE/'kemp.sha256').read_text().split()[0]
    full=pd.read_csv(p)
    data=[]
    for i,g in full.groupby('cell'):
        assert np.allclose(g.t_ms,np.arange(800)+.45) and (g.voltage_mV==-110).all()
        means=-g.current_nA.to_numpy()[10:200].reshape(38,5).mean(1)*1000.
        data.extend((i,t,m) for t,m in zip(range(10,200,5),means))
    assert len(data)==190
    pd.DataFrame(data,columns=['cell','start_ms','negative_pA']).to_csv(HERE/'kemp5.csv',index=False)
if __name__=='__main__':run(Path(sys.argv[1]) if len(sys.argv)>1 else HERE/'kemp_recreated.csv')
