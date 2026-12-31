"""Recreate the interval plot from cycle.txt. See Delft.md for attribution."""
from pathlib import Path
import argparse
root=Path(__file__).resolve().parent
rows=[s.split() for s in (root/'cycle.txt').read_text('utf8').splitlines()[2:11]]
o=['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="718" viewBox="0 0 1000 718" role="img" aria-labelledby="name desc">',
'<title id="name">How much do two measurement settings tell us about a third?</title>',
'<desc id="desc">All observed minus YY points fall in the permitted intervals. The complete X and Z tables narrow each direct link interval by about one fifth to one third. Swapped results remain much less constrained.</desc>',
'<rect width="1000" height="718" rx="12" fill="#f7f7f2"/>',
'<g font-family="Segoe UI,Arial,sans-serif" fill="#19363e">']
def text(x,y,t,size=16,bold=400,anchor="start",color="#19363e"):
    o.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{bold}" fill="{color}" text-anchor="{anchor}">{t}</text>')
def bar(x,z,y,c,h):
    o.append(f'<line x1="{x:.2f}" x2="{z:.2f}" y1="{y}" y2="{y}" stroke="{c}" stroke-width="{h}" stroke-linecap="round"/>')
def mark(x,y):
    o.append(f'<circle cx="{x:.2f}" cy="{y}" r="7.5" fill="#ba4914" stroke="white" stroke-width="2.5"/>')
def pos(v):
    return 514+314*float(v)
text(32,33,"BOUNDED OBSERVER     /     R504                                     DELFT  ·  DATA REANALYSIS",14,650)
text(32,78,"What two settings allow for the third",34,650)
text(32,112,"Possible values of −YY under a common two-qubit model. Bars show allowed ranges, not sampling errors.",17)
bar(40,87,149,'#9baeb4',6)
text(102,155,'Two means',17)
bar(280,327,149,'#00736c',11)
text(343,155,'Complete outcome tables',17)
mark(617,149)
text(636,155,'Observed −YY',17)
for v in [-1,-.5,0,.5,1]:
    xx=pos(v)
    o.append(f'<path d="M{xx} 199V610" stroke="{("#66848b" if v==0 else "#cfdbd7")}" stroke-width="{(2 if v==0 else 1)}"/>')
    text(xx,189,str(v).replace('-','−'),16,500,'middle')
text(956,188,"Narrower",16,600,'end')
text(33,215,'DIRECT',14,700,color='#00736c')
text(33,403,'SWAPPED',14,700,color='#00736c')
for j,(name,lo,hi,l,h,obs,gain) in enumerate(rows):
    y=238+41*j+(22 if j>=4 else 0)+(7 if j==8 else 0)
    pretty=(name[:2]+'   '+name[2:]) if j>=4 else name[:2]+'   Ψ'+('+' if name[2]=='0' else '−')
    text(33,y+6,pretty,18,550)
    bar(pos(lo),pos(hi),y,'#9baeb4',6)
    bar(pos(l),pos(h),y,'#00736c',11)
    mark(pos(obs),y)
    text(953,y+6,f'{float(gain[:-1]):.1f}%',17,600,'end')
bar(32,965,627,'#baccc7',1)
text(32,651,'The pooled AC result reuses the four AC groups. Rounding may hide tiny changes in the bars.',15)
text(32,676,'Data adapted from Pompili, Hermans, Baier et al. (2021), 4TU.ResearchData, version 3, CC BY 4.0.',15)
text(32,699,'doi.org/10.4121/13600589.v3   ·   Analysis of published estimates. The original experiment used different tests.',14)
o.append('</g></svg>')
svg='\n'.join(o)+'\n'
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--write',action='store_true')
    if ap.parse_args().write:
        (root/'Delft.svg').write_text(svg,'utf8',newline='\n')
    assert (root/'Delft.svg').read_text('utf8')==svg
    print('Nine-row plot matches the computed interval table.')
