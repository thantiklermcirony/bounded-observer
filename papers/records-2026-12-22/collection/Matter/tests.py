"""Published-summary checks. No event refit, no likelihood-ratio claims."""
from math import sqrt
def main():
    xx=.08**2+.136**2
    yy=.04**2+.060**2
    xy=.90*.08*.04+.38*.136*.060
    print('OPAL sigma_x sigma_y correlation')
    print(*[f'{u:.7f}' for u in (sqrt(xx),sqrt(yy),xy/sqrt(xx*yy))])
    print('image x y distance2_in_local_quadratic beta_over_CF_5_flavours')
    for label,x,y in [('SU3',9/4,3/8),('SU2',8/3,2/3),('SO3',1.,1.)]:
        u,v=x-2.25,y-.37
        D=(u*u*yy-2*u*v*xy+v*v*xx)/(xx*yy-xy*xy)
        print(label,*[f'{a:.7f}' for a in [x,y,D,(11*x-20*y)/3]])
    b=.6732
    print('CMS W branching assumption: copies_times_correction, central and box')
    S=lambda b:3*b/(2*(1-b))
    print(*[f'{S(b+z*.0025):.7f}' for z in (0,-3,3)])
    assert S(b-3*.0025)>2.4 and S(b+3*.0025)<3.2
    print('g, Z invisible count if all light, heavy sequential leading lambda_Zg')
    for g in [3,4,5]:
        print(g,g,f'{1/(1+2*(g-3)):.6f}')
    print('CMS lambda_Zg = 1.10 +0.09 -0.08. ATLAS 1.12 +0.15 -0.13')
    print('CMS envelope factor at 3 lower widths vs each prediction')
    print(*[f'{(1.10-3*.08)*(1+2*(g-3)):.4f}' for g in [3,4,5]])
if __name__=='__main__':main()
