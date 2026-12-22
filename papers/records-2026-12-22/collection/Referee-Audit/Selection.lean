import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Scalar consequences of the instrument calculation. Units use r=3/5. -/
namespace Selection
theorem midpoint_cost (a b c err : ℝ) (line : 2*b=a+c)
    (bound0 : a ≤ err) (bound1 : c ≤ (9/25)*(1281/400)/(1+1281/400) + err)
    (boundMid : (9/25)*(1281/800)/(1+1281/800) - b ≤ err) :
    4/100 < err := by
  linarith

/-- Along a segment with unnormalized output linear in the input,
    agreement at the endpoints and midpoint fixes the success rate. -/
theorem slope_constraint (p0 p1 x : ℝ)
    (middle : (p0+p1)*(1+x) = p1*(2+x)) :
    p1 = (1+x)*p0 := by
  linarith

theorem global_bound (x p t : ℝ) (hx : 2 ≤ x) (hp : 0 ≤ p) (hcap : (1+x)*p ≤ 1)
    (ht : t ≤ 9/25) : p*(1+t*x) ≤ 43/75 := by
  have hx' : 0 ≤ x := by linarith
  have h := mul_nonneg hp (mul_nonneg (sub_nonneg.mpr ht) hx')
  have k := mul_nonneg hp (sub_nonneg.mpr hx)
  linarith

theorem retry_identity (w : ℝ) :
    (1+w)/7 + (6-w)/7 = 1 := by
  ring
#print axioms midpoint_cost
#print axioms slope_constraint
#print axioms global_bound
#print axioms retry_identity
end Selection
