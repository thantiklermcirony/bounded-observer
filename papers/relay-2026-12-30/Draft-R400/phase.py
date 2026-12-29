"""R400. Figure-level check only. No network. Optional PDF re-extraction.
Usage: python phase.py --source PATH_TO_ARXIV_2405.19408v2_PDF
Source DOI 10.48550/arXiv.2405.19408. Measured plot centres, Fig. 3c.
No inference on unknown shot counts or uncertainties.
"""
import argparse
from hashlib import sha256
from math import pi
from pathlib import Path

# Order of the figure, sites q2,q3,q4,q5. Unresolved first column omitted.
OBS = {"0001":1310, "0100":1312, "0010":1310, "1101":1299, "0111":1302,
       "1110":1296, "1011":1301, "0000":1080.5, "1001":1070.5, "1010":1070,
       "0011":1056, "1100":1048, "0110":1073, "0101":1056.5, "1111":1046}
DIGEST = "abdb8dbcc242d01860ad3fb23b5d4606e1b101c66d3c97efd10582333480381e"

def extract(path):
    import io
    import pdfplumber
    import numpy as np
    from PIL import Image
    assert sha256(path.read_bytes()).hexdigest() == DIGEST, "Different figure or PDF revision"
    with pdfplumber.open(path) as pdf:
        fig = pdf.pages[4].images[0]
        assert fig["srcsize"] == (1016,1559) and fig["name"]=="Im3"
        rgb=np.array(Image.open(io.BytesIO(fig["stream"].get_data())))
    def runs(ind):
        hits=np.flatnonzero(ind)
        return [(int(z[0]),int(z[-1])) for z in np.split(hits,np.where(np.diff(hits)>1)[0]+1) if len(z)]
    # Labels beneath markers. Interpret darker circles as occupied within
    # each tint. Explicitly do not use the predicted sign to select a dot.
    rows=[]
    for i in range(1,16):
        x=round(126.5+52.67*i)
        word="".join(str(int(rgb[y,x,1]<(126 if i<8 else 185))) for y in [1372,1418,1463,1508])
        assert word==list(OBS)[i-1]
        rows.append((x,word))
    def positions(cut):
        ink=np.max(rgb,axis=2)<cut
        for x,word in rows:
            wide=ink[1000:1339,x-6:x+7].sum(1)>=6
            groups=[(i,j) for i,j in runs(wide) if j-i>=4]
            assert len(groups)==1,(word,groups)
            i,j=groups[0]
            yield word,1000+(i+j)/2
        assert not any(j-i>=4 for i,j in runs(ink[1000:1339,120:133].sum(1)>=6))
    assert dict(positions(98))==OBS
    for cut in [85,90,95,100,105]:
        cur=dict(positions(cut))
        assert max(abs(cur[k]-OBS[k]) for k in OBS)<=2
    print("PDF digest matched. Marker extraction and five threshold checks reproduced.")

def audit():
    plus,minus=1081.5,1326.
    mid=(plus+minus)/2
    assert len(OBS)==15 and set(OBS)=={f"{i:04b}" for i in range(16)}-{"1000"}
    assert all((row<mid)==(w.count('1')%2==0) for w,row in OBS.items())
    print("Fig. 3c: 15 resolvable marker signs agree with parity. 1000 omitted.")
    groups=[("1100","0011"),("1010","0101"),("1001","0110")]
    means=[]
    for a,b in groups:
        assert a.count("1")==b.count("1")==2 and int(a,2)^int(b,2)==15
        mean=(OBS[a]+OBS[b])/2
        means.append(mean)
        print(a,b,"mean vertical coordinate %.2f pixels"%mean)
    diff=max(means)-min(means)
    assert diff==19.75
    print("Extreme pair-average difference %.2f pixels, %.3f rad or %.2f degrees."%
          (diff,pi*diff/(minus-plus),180*diff/(minus-plus)))
    print("At +/-2 pixels per marker and per tick: %.3f to %.3f rad (digitization only)."%
          (pi*(diff-4)/(minus-plus+4),pi*(diff+4)/(minus-plus-4)))

if __name__=="__main__":
    arg=argparse.ArgumentParser()
    arg.add_argument("--source",type=Path)
    inp=arg.parse_args()
    if inp.source:extract(inp.source)
    audit()
