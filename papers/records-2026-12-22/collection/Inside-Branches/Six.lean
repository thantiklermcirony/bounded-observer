import Mask
noncomputable section
open Mask
namespace Six

def p : Fin 4 → ℝ := ![0,1/8,1/2,1]
def w : Fin 4 → ℝ := ![21/70,-32/70,14/70,-3/70]

theorem valid : (∀ i, 0 ≤ p i ∧ p i ≤ 1) ∧ (∑ i, |w i|) = 1 ∧ matching p w 2 := by
  refine ⟨?_,?_,?_⟩
  · intro i; fin_cases i <;> norm_num [p]
  · norm_num [w,Fin.sum_univ_succ]
  · intro j l
    interval_cases j <;> norm_num [p,w,Fin.sum_univ_succ]

theorem same (e : Bool) (q : Query) (h : e.toNat + cost q ≤ 6) :
    moment p w 1 e q = moment p w (-1) e q :=
  hidden p w valid.2.2 e q h

set_option maxHeartbeats 1000000 in
theorem see :
    let v := Evidence.overlap 4 5
    let s := output p w 1 v 16
    output p w (-1) v 16 = -s ∧
    58233/100000 < (1+s)/2 ∧ (1+s)/2 < 58234/100000 := by
  norm_num [output,p,w,Fork.passage,Fork.gain,Fork.rho,Evidence.overlap,Fin.sum_univ_succ]
end Six

#print axioms Six.valid
#print axioms Six.same
#print axioms Six.see
