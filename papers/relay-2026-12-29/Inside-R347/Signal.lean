import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Scalar checks for the physical two-rail protocol.
h0 and h1 are the diagonal entries of the Hermitian part
of the relative kick. p is its mixing probability in the other basis.
The trace reduction and choice of measurements are specified in Device.md.
-/
namespace Signal347
noncomputable section

def oneRead (a b : ℝ) := -(a+b)/2

def three (a b p : ℝ) :=
  (a^2+b^2 - (a*((1-p)*a+p*b)+b*(p*a+(1-p)*b)))/4

theorem trace_difference (a b p : ℝ) : three a b p = p*(a-b)^2/4 := by
  unfold three
  ring

theorem cubic (p : ℝ) : three (-1) (2*p-1) p =
    (1-oneRead (-1) (2*p-1))^3 := by
  rw [trace_difference]
  unfold oneRead
  ring

theorem unit_score : 2*three (-1) 1 1 = 2 := by
  rw [trace_difference]
  norm_num

theorem product_bound (a b c d : ℝ)
    (h : a^2+b^2 ≤ 1) (g : c^2+d^2 ≤ 1) : a*c+b*d ≤ 1 := by
  linarith [sq_nonneg (a-c),sq_nonneg (b-d)]

theorem mix_bound {x y t : ℝ} (h : x ≤ 1) (g : y ≤ 1)
    (ht : 0 ≤ t) (hu : t ≤ 1) : t*x+(1-t)*y ≤ 1 := by
  linarith [mul_nonneg ht (sub_nonneg.mpr h),
    mul_nonneg (sub_nonneg.mpr hu) (sub_nonneg.mpr g)]

theorem between {p x y : ℝ} (h : x ≤ (1-p)^3) (g : y ≤ (1-p)^3)
    (test : 1 < x+y) : 1 < 2*(1-p)^3 := by
  linarith

end
end Signal347
#print axioms Signal347.trace_difference
#print axioms Signal347.cubic
#print axioms Signal347.unit_score
#print axioms Signal347.product_bound
#print axioms Signal347.mix_bound
#print axioms Signal347.between
