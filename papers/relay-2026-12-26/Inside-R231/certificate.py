"""Integer right inverses for conserved-jet interpolation."""
from stream import check
from pathlib import Path
def table(name,x):
    return 'def '+name+' : List (List ℤ) := [\n'+',\n'.join('  ['+', '.join(map(str,r))+']' for r in x)+'\n]\n'

def statement():
    ans=''
    for m in range(3):
        A,B,den,d,p=check(m)
        ans+=table('stream'+str(m),A)+table('rightT'+str(m),zip(*B))+'def denom'+str(m)+' : ℤ := '+str(den)+'\n'
    return ans
if __name__=='__main__':
    assert statement() in Path(__file__).with_name("Record.lean").read_text(encoding="utf-8")
    print('Three exact selected streaming matrices, right inverses and denominators match Record.lean.')
