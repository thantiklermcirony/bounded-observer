"""Empirical exceedance series for the local reader. Uses precisely the same samples as lhcb.py."""
from lhcb import *
import json
if __name__=='__main__':
    folder=Path(sys.argv[1]);verify(folder)
    with uproot.open(Partial(folder)) as root:
        tree=root['DecayTree']
        data=np.stack([tree[f'H{i}_P{ax}'].array(entry_stop=3000,library='np') for i in range(1,4) for ax in 'XYZ'],axis=-1)
    tracks=data.reshape(3000,3,3)
    ans=[]
    for mass in [493.677,139.57039]:
        er=solve(pair(velocity(tracks,mass)[0]))
        ans.append([int(np.sum(er>i/10000)) for i in range(501)])
    print(json.dumps(ans,separators=(',',':')))
