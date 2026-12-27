"""R300. Exact curve formulas displayed in the interactive example."""
from math import sqrt

def samples():
    bias=[]
    for i in range(101):
        x=i/100
        y=(1-x)/2
        norm=sqrt(x*x+2*y*y)
        # Best prewritten list is the sign of the weighted sum, with
        # ties split symmetrically. This uses the same joint majority
        # construction as Classical.md for the balanced choices.
        score=.5+.5*norm
        listed=max(.75,.5+.5*x)
        if x<.5:
            # With independent uniform input the two equal lighter
            # questions and the first form a strict triangle for 0<x<.5.
            assert listed==.75
        bias.append([x,y,score,listed,.5+.5*x/norm,.5+.5*y/norm])
    return dict(weights=bias,spectra=[[[z/100,r/100,sqrt(1+(z/100)**2+(r/100)**2),
                sqrt((1+z/100)**2+(r/100)**2),sqrt((1-z/100)**2+(r/100)**2)]
                for z in range(-200,201)] for r in (0,50,100)])
