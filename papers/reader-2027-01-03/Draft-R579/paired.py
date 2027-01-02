"""Replay a pre-specified raw Bell-SWAP contrast. Standard Python, no provider access."""
from pathlib import Path
import json,math,sys

def need(b,why):
    if not b: raise ValueError(why)
def positive(bits):
    need(type(bits) is str and len(bits)==8 and not set(bits)-set('01'),'eight raw bits required')
    return sum(bits[i:i+2]=='11' for i in range(0,8,2))%2==0
def count(raw):
    need(type(raw) is dict and raw,'nonempty histogram required')
    for n in raw.values(): need(type(n) is int and n>0,'positive integer counts required')
    return sum(raw.values()),sum(n for key,n in raw.items() if positive(key))

def bounds(n,k,l):
    return abs(k-l),min(k+l,2*n-k-l)
def exponents(n,k,l,m=None):
    # Admissible discordant totals have fixed parity. Missing m gives sharp lower bound.
    small,large=bounds(n,k,l)
    if m is None:m=large
    need(type(m) is int and small<=m<=large and (m+k-l)%2==0,
         'inconsistent disagreement count')
    return (m+k-l)//2,m
def qualifies(u,m):
    return 3**u >= 100 * (1<<m)
def score(u,m):
    return round(u*math.log10(3)-m*math.log10(2),9)
def analyse(data):
    need(type(data) is dict and data.get('protocol')=='Bell-sign-1','unknown protocol')
    source=data.get('source')
    need(source in ('local-simulation','external-observations'),'label the source')
    need(data.get('ordered_blocks') is True and data.get('preassigned_pairs') is True,
         'requires prior pairing and ordered, complete blocks')
    need(data.get('all_shots_included') is True,'no postselection')
    blocks=data.get('blocks')
    need(type(blocks) is list and len(blocks)>0,'missing observations')
    u=m=N=0
    floor_u=floor_m=0
    first=floor_first=None
    total_k=total_l=0
    for i,b in enumerate(blocks,1):
        need(type(b) is dict and type(b.get('index')) is int and b['index']==i,'block order')
        n,k=count(b.get('vacuum'))
        n2,l=count(b.get('precursor'))
        need(n==n2 and type(b.get('pairs')) is int and n==b['pairs'],'unmatched block sizes')
        a,d=exponents(n,k,l,b.get('disagree'))
        h,f=exponents(n,k,l)
        N+=n
        total_k+=k
        total_l+=l
        u+=a
        m+=d
        floor_u+=h
        floor_m+=f
        if first is None and qualifies(u,m):first=N
        if floor_first is None and qualifies(floor_u,floor_m):floor_first=N
    need(type(data.get('total_pairs')) is int and data['total_pairs']==N,'pair total')
    ga,gd=exponents(N,total_k,total_l)
    return {'protocol':'Bell-sign-1','source':source,'pairs':N,
            'scope':'conditional raw signed contrast only',
            'endpoint_numerator_power_of_three':u,'endpoint_denominator_power_of_two':m,
            'endpoint_log10_lower_bound':score(u,m),'first_crossing_pairs':first,
            'first_crossing_without_disagreements':floor_first,
            'pooled_endpoint_log10_lower_bound':score(ga,gd),
            'ordered_blocks_endpoint_log10_lower_bound':score(floor_u,floor_m),
            'raw_mean_difference':round(2*(total_k-total_l)/N,9),
            'conditional_null':'E[vacuum sign - precursor sign | earlier pairs] <= 0 at every step',
            'decision':'CONTRAST DETECTED' if first is not None else 'INCONCLUSIVE'}
def read(path):
    def unique(seq):
        out=dict(seq)
        need(len(out)==len(seq),'repeated field')
        return out
    return json.loads(Path(path).read_text(encoding="utf8"),object_pairs_hook=unique)
if __name__=='__main__':
    if len(sys.argv)!=2: raise SystemExit("Use python paired.py observations.json")
    try: print(json.dumps(analyse(read(sys.argv[1])),indent=2))
    except (ValueError,TypeError,OSError) as e: raise SystemExit(f"INCONCLUSIVE: {e}")
