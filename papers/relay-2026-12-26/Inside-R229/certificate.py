"""Write the exact ten equations and ten rational certificates for Lean."""
from law import columns,evolve,invert,Q
from math import lcm
from pathlib import Path

def form(row,prefix):
    text=''
    for i,v in enumerate(row):
        if v:
            text+=(' + ' if v>0 else ' - ')+str(abs(v))+' * '+prefix+str(i)
    return text.strip().lstrip('+ ')

def statement():
    A=columns(evolve())
    A=[[int(x*lcm(*(v.denominator for v in r))) for x in r] for r in A]
    # Each line clears positive row denominators. Each proof clears
    # the denominators of one inverse row by multiplying its target.
    B=invert(A)
    out=['theorem local_matrix (x0 x1 x2 x3 x4 x5 x6 x7 x8 x9 : ℝ)']
    for i,r in enumerate(A):out.append(f"    (h{i} : {form(r,'x')} = 0)")
    out.append('    : '+' ∧ '.join('x'+str(i)+' = 0' for i in range(10))+' := by')
    out.append('  refine ⟨?_,?_,?_,?_,?_,?_,?_,?_,?_,?_⟩')
    for i,r in enumerate(B):
        den=lcm(*(v.denominator for v in r))
        row=[int(x*den) for x in r]
        out.append('  · have cert : '+str(den)+' * x'+str(i)+' = 0 := by')
        out.append('      linear_combination '+form(row,'h'))
        out.append('    exact (mul_eq_zero.mp cert).resolve_left (by norm_num)')
    return '\n'.join(out)+'\n'
if __name__=='__main__':
    assert statement() in Path(__file__).with_name("Record.lean").read_text(encoding="utf-8")
    print('All ten cleared rows and inverse combinations match Record.lean.')
