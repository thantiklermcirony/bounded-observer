import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith

/-!
Two calibration inequalities for R358. The a,x,y variables specify the
probability for an unknown preparation and binary test. A single pulse of
unit phase u + i v produces a + u x + v y.
-/
namespace Reference358

theorem quadrature {a y : ℝ} (p : 0 ≤ a+y) (q : a+y ≤ 1)
    (r : 0 ≤ a-y) (s : a-y ≤ 1) : |y| ≤ 1/2 := by
  rw [abs_le]
  constructor <;> linarith

theorem single {a x y c d : ℝ} (hc : |c| ≤ 1) (hy : |y| ≤ 1/2) :
    a+c*x+d*y ≤ max (a+x) (a-x) + |d|/2 := by
  have hx : c*x ≤ |x| := by
    calc
      _ ≤ |c*x| := le_abs_self _
      _ = |c| * |x| := abs_mul c x
      _ ≤ 1*|x| := mul_le_mul_of_nonneg_right hc (abs_nonneg _)
      _ = |x| := one_mul _
  have hz : d*y ≤ |d| * (1/2) := by
    apply le_trans (le_abs_self _)
    rw [abs_mul]
    exact mul_le_mul_of_nonneg_left hy (abs_nonneg _)
  have h := le_max_left (a+x) (a-x)
  have k := le_max_right (a+x) (a-x)
  rcases le_total 0 x with l|l
  · rw [abs_of_nonneg l] at hx
    linarith
  · rw [abs_of_nonpos l] at hx
    linarith

theorem calibration_cut {a x y c d : ℝ} (hc : |c| ≤ 1) (hy : |y| ≤ 1/2)
    (hd : |d| ≤ 7/10) :
    a+c*x+d*y ≤ 96/100 ∨ 61/100 ≤ max (a+x) (a-x) := by
  by_cases h : 61/100 ≤ max (a+x) (a-x)
  · exact Or.inr h
  left
  linarith [single (a:=a) (x:=x) (d:=d) hc hy]

theorem main_cut {t d : ℝ} (hd : 7/10 ≤ |d|)
    (H : d^2*(1/4-t) ≤ 4*t^2) (T : 0 ≤ t) : 12/100 < t := by
  by_contra! h
  have h₂ : (7/10)^2 ≤ d^2 := by
    simpa [sq_abs] using (pow_le_pow_left₀ (show (0:ℝ) ≤ 7/10 by norm_num) hd 2)
  have u := mul_le_mul_of_nonneg_right h₂ (show 0 ≤ 1/4-t by linarith)
  nlinarith [mul_nonneg (sub_nonneg.mpr h) (show 0 ≤ 12/100+t by linarith)]

theorem double {c d : ℝ} (disk : c^2+d^2 ≤ 1) :
    (1-(c^2-d^2))^2 + (2*c*d)^2 ≤ (1+d^2)^2 := by
  nlinarith only [mul_nonneg (sq_nonneg c) (sub_nonneg.mpr disk),
    sq_nonneg (c^2)]

end Reference358

#print axioms Reference358.quadrature
#print axioms Reference358.single
#print axioms Reference358.calibration_cut
#print axioms Reference358.main_cut
#print axioms Reference358.double
