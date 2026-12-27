"""Offline display data. All measurements shown are calculated."""
import sphere,two
def samples():
    rows=[]
    for n in range(25,101):
        p=n/100
        r,t=sphere.responses(p,*sphere.choose(p))
        rows.append([n,100*two.value(p),100*sphere.value(p),25+75*r,25+75*t])
    return dict(rows=rows)
