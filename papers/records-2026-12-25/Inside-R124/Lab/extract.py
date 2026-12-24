"""Optional source extraction. Pass the downloaded arXiv PDF as the only argument."""
import sys,hashlib,csv
from pathlib import Path
import pdfplumber
p=Path(sys.argv[1])
assert hashlib.sha256(p.read_bytes()).hexdigest()=='41176aea04c615db640ee65e61ecd4d0526d0b176692386e0dcfa75bc7009fd4'
with pdfplumber.open(p) as pdf:
    z=pdf.pages[6]
    top=z.lines[0]['top']
    base=z.lines[1]['top']
    left=z.lines[6]['x0']
    right=z.lines[20]['x0']
    assert 194<base-top<195 and 240<right-left<241
    values={}
    for v in z.curves:
        if len(v['pts'])!=5 or not 4.55<v['width']<4.6:continue
        if v['x0']>360 and v['top']>218:continue # two legend symbols
        x=(v['x0']+v['x1'])/2
        y=(v['top']+v['bottom'])/2
        t=70*(x-left)/(right-left)
        T=2*round(t/2)
        assert abs(t-T)<.03
        color=tuple(v['stroking_color'])
        assert (T,color) not in values
        values[T,color]=.7*(base-y)/(base-top)
    assert len(values)==72
    print('microseconds,clock_visibility,control_visibility')
    for T in range(0,71,2):
        print('%d,%.5f,%.5f'%(T,values[T,(0,0,1)],values[T,(1,0,0)]))
