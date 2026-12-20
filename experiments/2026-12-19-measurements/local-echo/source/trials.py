"""Ideal all-live two-station illustration only. Decimal binomial recurrence."""
from decimal import Decimal as D,localcontext
with localcontext() as ctx:
    ctx.prec=50
    n=20000
    pa,pb=[(D(z)/390625)**2 for z in (85376,90496)]
    threshold=int(n*(pa+pb)/2)+1
    print('B if return count reaches',threshold,'in',n,'independent trials.')
    for p,label in [(pa,'A'),(pb,'B')]:
        w=(1-p)**n
        cdf=w
        for j in range(1,threshold):
            w=w*(n-j+1)*p/j/(1-p)
            cdf+=w
        print(label,'p',p,'mistake probability',1-cdf if label=='A' else cdf)
