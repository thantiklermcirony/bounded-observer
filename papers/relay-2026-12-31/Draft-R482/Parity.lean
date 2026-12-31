import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
namespace Parity482

theorem three_rows (u det per : ℝ)
    (h : 9*u+det^2/2 = 9+per^2/2) : 1 ≤ u+2*(det^2/27) := by
  nlinarith [sq_nonneg per,sq_nonneg det]

theorem boundary (t : ℝ) (ht : 0≤t) (k : t≤1) :
    27*(1-t^2)^2 ≤ 27-18*t^2-8*t^3-t^4 := by
  have h : 0≤9-2*t-7*t^2 := by nlinarith
  nlinarith [mul_nonneg (sq_nonneg t) h]

theorem five_rows (t : ℝ) (ht : 0≤t) (k : t^2≤3/4) :
    3*(3-2*t^2)^2 ≤ 27-18*t^2-8*t^3-t^4 := by
  have h : 0≤18-8*t-13*t^2 := by nlinarith
  nlinarith [mul_nonneg (sq_nonneg t) h]

theorem cubic (a b c t z : ℝ) (ha : 0 ≤ a) (ht : 0 ≤ t) (hz : 0 ≤ z)
    (h : b ≤ 3*a*z^2) (d : 2*a*z^3<c) : 0 < a*t^3-b*t+c := by
  have e : a*t^3-b*t+c = a*(t-z)^2*(t+2*z)+(3*a*z^2-b)*t+(c-2*a*z^3) := by ring
  rw [e]
  exact add_pos_of_nonneg_of_pos (add_nonneg
    (mul_nonneg (mul_nonneg ha (sq_nonneg _)) (by linarith))
    (mul_nonneg (by linarith) ht)) (by linarith)

theorem margins (t : ℝ) (p : 0≤t) :
    0<2*t^3-33/100*t+87/1600 ∧ 0<50*t^3-24/5*t+3/5 ∧ 0<80/3*t^3-9/2*t+3/4 := by
  refine ⟨cubic _ _ _ t (235/1000) ?_ p ?_ ?_ ?_,cubic _ _ _ t (18/100) ?_ p ?_ ?_ ?_,
    cubic _ _ _ t (238/1000) ?_ p ?_ ?_ ?_⟩ <;> norm_num

theorem parity_end (a j u det J W U : ℝ)
    (b : 0≤a) (p : 0≤j) (c : a*j≤1/2)
    (h : (3+9*a)/4≤u+2*det) (d : 0≤det) (k : 0≤J)
    (f : W=u-1+det+J*a) (g : U=2*u/3+j*(1-u/3)*a) :
    U-W ≤ 12*(1-a)*((1+j*a)/16) := by
  have z := mul_le_mul_of_nonneg_left h (show 0 ≤ (1+a*j)/3 by nlinarith)
  nlinarith [mul_nonneg k b, mul_le_mul_of_nonneg_right c d]

theorem midpoint (a j U W : ℝ)
    (above : W≤U) (below : U-W≤12*(1-a)*((1+j*a)/16)) :
    |W-(U-6*(1-a)*((1+j*a)/16))| ≤ 6*(1-a)*((1+j*a)/16) := by
  exact abs_le.mpr ⟨by linarith, by linarith⟩

end Parity482

#print axioms Parity482.three_rows
#print axioms Parity482.boundary
#print axioms Parity482.five_rows
#print axioms Parity482.cubic
#print axioms Parity482.margins
#print axioms Parity482.parity_end
#print axioms Parity482.midpoint
