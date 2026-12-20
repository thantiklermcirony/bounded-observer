"""Release aggregate comparisons only. Run after the optional voltage replay."""
from pathlib import Path
import pandas as pd
import sys
R=Path(__file__).resolve().parent
def main(root):
    a=pd.read_csv(root/'rival_scores.csv')
    b=pd.read_csv(root/'external_units.csv')
    c=pd.read_csv(root/'scale_free_scores.csv')
    rows=[]
    for tag,data in [('Clerx',a[a.archive=='Clerx']),('Kemp',a[a.archive=='Kemp']),('UHN',a[a.archive=='UHN']),('UHN_flat',a[(a.archive=='UHN')&(a.flat==1)]),('UHN_refit',b[b.archive=='UHN_refit']),('discordant',c)]:
        z=data[['last','pair','ten']].mean()
        rows.append(dict(archive=tag,n=len(data),**z.to_dict(),persistence=data.keep.mean() if 'keep' in data else None,beats_last=(data.pair<data['last']).sum(),beats_ten=(data.pair<data.ten).sum()))
    pd.DataFrame(rows).to_csv(R/'cross_summary.csv',index=False)
if __name__=='__main__':main(Path(sys.argv[1]) if len(sys.argv)>1 else R)
