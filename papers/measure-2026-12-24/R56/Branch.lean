import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
Scalar square-root branch estimates. The endpoint x = -D is included.
No spectral decomposition or physical branch choice is asserted here.
-/
namespace FrameBranch
noncomputable section

def G (D x : ℝ) : ℝ := 2*D*(Real.sqrt (1+x/D)-1)

variable {D x d L : ℝ}

theorem radicand (hD : 0 < D) (hx : -D ≤ x) : 0 ≤ 1 + x/D := by
  field_simp
  linarith

theorem branch_eq (hD : 0 < D) (hx : -D ≤ x) :
    G D x = x - G D x ^ 2 / (4*D) := by
  have sq := Real.sq_sqrt (radicand hD hx)
  unfold G
  field_simp at sq ⊢
  linarith

theorem rationalized (hD : 0 < D) (hx : -D ≤ x) :
    G D x * (Real.sqrt (1+x/D)+1) = 2*x := by
  have sq := Real.sq_sqrt (radicand hD hx)
  unfold G
  field_simp at sq ⊢
  linarith

theorem branch_abs (hD : 0 < D) (hx : -D ≤ x) : |G D x| ≤ 2*|x| := by
  calc
    _ ≤ |G D x| * (Real.sqrt (1+x/D)+1) :=
      le_mul_of_one_le_right (abs_nonneg _) (le_add_of_nonneg_left (Real.sqrt_nonneg _))
    _ = |G D x * (Real.sqrt (1+x/D)+1)| := by
      rw [abs_mul, abs_of_nonneg (show 0 ≤ Real.sqrt (1+x/D)+1 by positivity)]
    _ = _ := by rw [rationalized hD hx, abs_mul, abs_of_pos zero_lt_two]

/-- Exact factorization avoids differentiating the square root at its endpoint. -/
theorem remainder_eq (hD : 0 < D) (hx : -D ≤ x) :
    G D x - x + x^2/(4*D) = (G D x)^2*(x+G D x)/(16*D^2) := by
  have diff : G D x - x = -(G D x ^ 2 / (4*D)) := by linarith [branch_eq hD hx]
  calc
    _ = (x-G D x)*(x+G D x)/(4*D) := by rw [diff]; ring
    _ = _ := by
      rw [show x-G D x = G D x ^ 2/(4*D) by linarith]
      ring

theorem cubic_sharp (hD : 0 < D) (hx : -D ≤ x) :
    |G D x - x + x^2/(4*D)| ≤ (3/4)*|x|^3/D^2 := by
  have hg := branch_abs hD hx
  have hs : |x+G D x| ≤ 3*|x| := by linarith [abs_add_le x (G D x)]
  rw [remainder_eq hD hx, abs_div, abs_mul, abs_pow,
    abs_of_pos (show 0 < 16*D^2 by positivity)]
  calc
    _ ≤ (2*|x|)^2*(3*|x|)/(16*D^2) := by gcongr
    _ = _ := by ring

/-- The constant 3/4 is attained at the allowed lower endpoint. -/
theorem saturation (hD : 0 < D) :
    |G D (-D) - (-D) + (-D)^2/(4*D)| = (3/4)*|-D|^3/D^2 := by
  have endpt : G D (-D) = -2*D := by
    unfold G
    rw [neg_div, div_self hD.ne', add_neg_cancel, Real.sqrt_zero]
    ring
  rw [endpt, abs_neg, abs_of_pos hD]
  have aux : -2*D - (-D) + (-D)^2/(4*D) = -(3/4*D) := by field_simp; ring
  rw [aux, abs_neg, abs_of_pos (by positivity : 0 < 3/4*D)]
  field_simp

theorem cubic (hD : 0 < D) (hx : -D ≤ x) :
    |G D x - x + x^2/(4*D)| ≤ |x|^3/D^2 := by
  apply (cubic_sharp hD hx).trans
  apply div_le_div_of_nonneg_right _ (sq_nonneg D)
  linarith [show 0 ≤ |x|^3 by positivity]

theorem shifted (hD : 0 < D) (hx : -D ≤ x) (hL : |x| ≤ L) (hd : |d| ≤ L) :
    |G D x - x + d^2/(4*D)| ≤ L^3/D^2 + L/(2*D)*|x-d| := by
  have hl := (abs_nonneg x).trans hL
  have hs : |x+d| ≤ 2*L := by linarith [abs_add_le x d]
  rw [show G D x - x + d^2/(4*D) =
    G D x - x + x^2/(4*D) + (-(x-d)*(x+d)/(4*D)) by ring]
  refine (abs_add_le _ _).trans (add_le_add ((cubic hD hx).trans ?_) ?_)
  · gcongr
  · rw [abs_div, abs_mul, abs_neg, abs_of_pos (show 0 < 4*D by positivity)]
    calc
      _ ≤ |x-d| * (2*L)/(4*D) := by gcongr
      _ = _ := by ring

def Z (p x y : ℝ) : ℝ := (p*Real.sqrt (1+x)+(1-p)*Real.sqrt (1+y))^2-1

theorem weighted_variance (p x y : ℝ) (hx : -1 ≤ x) (hy : -1 ≤ y) :
    Z p x y = p*x+(1-p)*y -
      p*(1-p)*(Real.sqrt (1+x)-Real.sqrt (1+y))^2 := by
  have sx := Real.sq_sqrt (show 0 ≤ 1+x by linarith)
  have sy := Real.sq_sqrt (show 0 ≤ 1+y by linarith)
  unfold Z
  linarith only [congrArg (fun a => p*a) sx, congrArg (fun a => (1-p)*a) sy]

theorem root_average (p x y : ℝ) (hp : 0 ≤ p) (hp' : p ≤ 1) :
    Real.sqrt (1+Z p x y) = p*Real.sqrt (1+x)+(1-p)*Real.sqrt (1+y) := by
  have h := sub_nonneg.mpr hp'
  unfold Z
  rw [add_sub_cancel, Real.sqrt_sq (by positivity)]

#print axioms radicand
#print axioms branch_eq
#print axioms rationalized
#print axioms branch_abs
#print axioms remainder_eq
#print axioms cubic_sharp
#print axioms saturation
#print axioms cubic
#print axioms shifted
#print axioms weighted_variance
#print axioms root_average
end
end FrameBranch
