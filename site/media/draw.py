"""Draw the editorial figures. Run with Python 3.11. Optional --png requires resvg-py and Georgia.
The site uses the checked-in exports, so the renderer is not a build dependency."""
from pathlib import Path
from math import sin,cos,pi
from random import Random
import sys
p=Path(__file__).resolve().parent
ink='#0c3237'
paper='#fbf8ef'
jade='#006659'
fire='#dc4c2b'
gold='#e6b768'
def svg(w,h,title,b):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img"><title>{title}</title>{b}</svg>\n'
def save(name,s):
    (p/name).write_text(s,encoding='utf-8',newline='\n')
def dot(x,y,r,color,extra=''):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}" fill="{color}" {extra}/>'
def ring(x,y,r,col,t=.8,opts=''):
    return dot(x,y,r,'none',f'stroke="{col}" stroke-width="{t}" {opts}')
def line(d,col,t=1,opts=''):
    return f'<path d="{d}" stroke="{col}" stroke-width="{t}" fill="none" {opts}/>'
def path(pts):
    return 'M'+' '.join(f'{a:.1f},{b:.1f}' for a,b in pts)
def rect(x,y,w,h,col):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{col}"/>'
def label(x,y,s,n,fill,f='Georgia',extra=''):
    return f'<text x="{x}" y="{y}" font-family="{f}" font-size="{n}" fill="{fill}" {extra}>{s}</text>'
def figure():
    rng=Random(326)
    a=ring(310,304,268,ink,1.25)+ring(310,304,277,jade,.6,'opacity=".6"')
    ticks=[]
    for i in range(160):
        t=2*pi*i/160
        ticks.append(path([(310+j*cos(t),304+j*sin(t)) for j in (268,281 if i%10==0 else 274 if i%2==0 else 271)]))
    a+=line(''.join(ticks),ink,.95)
    a+='<defs><clipPath id="disc"><circle cx="310" cy="304" r="258"/></clipPath></defs><g clip-path="url(#disc)">'
    a+=rect(44,38,532,532,ink)
    for i in range(274):
        x,y=rng.uniform(43,573),rng.uniform(45,457)
        a+=dot(x,y,rng.uniform(.38,1.32),paper if i%7 else gold,f'opacity="{rng.uniform(.35,.94):.2f}"')
    for i in range(6):
        a+=ring(410,175,48+i*26,'#b2d8c8',.8,'opacity=".34"'+(' stroke-dasharray="2 5"' if i%2 else ''))
    for x,y in ((142,211),(252,144),(338,271),(488,238),(368,106),(107,313)):
        a+=line(f'M{x-5} {y}h10M{x} {y-5}v10',paper,1)
    a+=dot(410,175,32,'#f46039')
    for i in range(23):
        y=147+i*2.5; q=(32**2-(y-175)**2)**.5
        a+=line(f'M{410-q:.1f} {y}h{2*q:.1f}',gold,.5,'opacity=".75"')
    a+=line('M-20 340Q286 65 674 213','#f1deaf',.85,'stroke-dasharray="6 7" opacity=".72"')
    a+=line('M209 351Q177 97 410 175',paper,2.5)
    a+=line('M410 175Q410 370 209 351',gold,2.5)
    a+='<path d="M240 193l4 -16l-15 6z" fill="#fbf8ef"/><path d="M345 332l-16 5l10 -14z" fill="#e6b768"/>'
    a+=dot(410,175,5,ink)+dot(410,175,2.4,paper)
    # Engraved ridges. One observer at the local high point.
    for layer,(y0,slope,amp,color) in enumerate([(380,-.12,19,'#1f655f'),(408,-.05,20,'#387969'),(439,.03,21,'#79a68d')]):
        points=[(x,y0+slope*(x-300)+amp*sin(x*.023+layer)+7*cos(x*.064)+rng.uniform(-2,2)) for x in range(25,617,4)]
        a+=f'<path d="{path(points)}V590H25Z" fill="{color}"/>'
        for j in range(6):
            a+=line(path([(x,y+j*5) for x,y in points[::2]]),paper,.5,'opacity=".30"')
    pts=[(23,395),(62,405),(113,391),(171,385),(197,379),(217,379),(242,389),(259,410),(327,451),(451,493),(605,512)]
    a+=f'<path d="{path(pts)}V600H20Z" fill="{paper}"/>'
    for i in range(46):
        b=[(x,y+5+i*4.6+(min(i,9)*sin(.035*x+i*.09))) for x,y in pts]
        a+=line(path(b),jade if i%7==0 else ink,.85 if i%3 else 1.8)
    a+='<path d="M204 351l8 -1l2 13l-2 4l3 12h-4l-3 -10l-2 10h-4l2 -14l-4 -1z" fill="#f66038"/>'
    a+=dot(208,345,4,paper)+ring(208,345,11,paper,1.1)
    a+='</g>'
    a+=line('M16 304H63M560 304h45M310 12v41M310 555v42',jade,1)
    a+=dot(310,27,3.8,fire)+dot(42,304,4,fire)
    return a
art=figure()
save('return.svg',svg(620,610,'A signal goes out from a figure on a ridge, crosses the sky and returns.',art))
icon=dot(32,32,30,ink)+ring(32,32,22,paper,1.3)+line('M12 40Q29 8 48 20Q49 47 12 40',paper,3)+dot(48,20,6,'#ff784d')+dot(13,40,4,gold)
save('mark.svg',svg(64,64,'A round trip',icon))
def cover(w,h):
    k=h/630
    b=rect(0,0,w,h,paper)+f'<g transform="translate({w-631*k:.2f} {14*k:.2f}) scale({k:.4f})">{art}</g>'
    b+=f'<g transform="translate(53 {h/2-140:.1f})">'
    b+=label(2,12,'DANIEL JOHN MURRAY',17,jade,'Arial','font-weight="bold" letter-spacing="3"')
    b+=label(0,111,'The Bounded',82,ink)+label(0,199,'Observer',82,ink)
    b+=line('M4 231h116',fire,3)+label(2,284,'Go out. Come back. Compare.',33,jade,'Georgia','font-style="italic"')+'</g>'
    return svg(w,h,'The Bounded Observer. Go out. Come back. Compare.',b)
save('entrance.svg',cover(1200,450))
save('share.svg',cover(1200,630))
if '--png' in sys.argv:
    from resvg_py import svg_to_bytes
    for n in ['share','entrance']:
        (p/(n+'.png')).write_bytes(svg_to_bytes(svg_string=(p/(n+'.svg')).read_text(encoding='utf8')))
