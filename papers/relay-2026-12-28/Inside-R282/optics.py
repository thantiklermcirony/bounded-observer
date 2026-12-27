"""Historical readout cross-check. Clarke et al., Phys. Rev. A 64, 012303
(2001). https://arxiv.org/pdf/quant-ph/0008028 v2, Fig. 5, Table I and IV A.
Vector rectangle heights measured in PDF points to 0.001. In the last
antitrine cluster no third rectangle was drawn. Zero here means no plotted
height. The reference PDF is not redistributed. To reproduce the extraction
as well as the default calculations, pass the downloaded paper as --source.
"""
import argparse,hashlib
from pathlib import Path
from math import asin,pi
import numpy as np
heights=np.array([[77.511,27.067,27.477],[20.915,89.404,22.556],
                  [18.865,20.505,93.095],[2.870,61.927,67.258],
                  [56.185,3.691,73.000],[60.286,72.179,0.]])
def readpdf(file):
    import pdfplumber
    assert hashlib.sha256(Path(file).read_bytes()).hexdigest()=='3daea51adbb3a6d0ebf20261ab0e064fca9e04ad457cf99b7c081916e342efa1'
    with pdfplumber.open(file) as doc:
        p=doc.pages[7]
        bars=sorted(set((round(z['x0'],3),round(z['height'],3)) for z in p.rects
              if 350<z['x0']<560 and 7<z['width']<8 and abs(z['bottom']-193.227)<.01))
        assert len(bars)==17 and bars[-1][0]==538.588
        calc=np.zeros((6,3))
        for x,h in bars:
            i,j=divmod(x-360.422+1,34.15)
            calc[int(i),int(j//7.55)]=h
        np.testing.assert_allclose(calc,heights,rtol=0.,atol=1e-7)
        assert '0.491' in doc.pages[10].extract_text()
        print('Pinned PDF matched the 17 visible bar heights.')
def info(D):
    q=D/D.mean(axis=0)
    yes=D>0
    return np.sum(D[yes]*np.log2(q[yes]))/3
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--source')
    opt=parser.parse_args()
    if opt.source:readpdf(opt.source)
    P=heights/heights.sum(axis=1,keepdims=True)
    assert np.max(abs(heights.sum(axis=1)-132.466))<.5
    a,b=P[:3],P[3:]
    err=np.diag(b).mean()
    print('Plot reconstruction, row-normalized. No raw counts or confidence inference.')
    print('Trine guess %.6f. Antitrine forbidden output %.6f.'%(np.trace(a)/3,err))
    print('Information bits from trine and antitrine bars %.6f %.6f. Table I 0.312 and 0.491.'%(info(a),info(b)))
    assert abs(info(a)-.312)<.006 and abs(info(b)-.491)<.006
    print('Plug-in lower angle if exact qubit probabilities only %.6f degrees.'%(asin(1-3*err)*90/pi))
if __name__=='__main__':main()
