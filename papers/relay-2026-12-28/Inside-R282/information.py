"""A highly readable binary question need not exclude any label with certainty."""
from math import log2
def h(p):return -p*log2(p)-(1-p)*log2(1-p)
def main():
    v=.25
    mi=h((1-v*v)/3)-h(v*v)/3
    assert mi>log2(3/2)
    gap=1-1-2*v*v-2*v*v
    print('Symmetric perfect exclusion, lower information %.9f bits'%log2(3/2))
    print('Two identical records plus third overlap .25, binary readout %.9f bits, gap %.6f'%(mi,gap))
    print('More mutual information with no perfect exclusion.')
if __name__=='__main__': main()
