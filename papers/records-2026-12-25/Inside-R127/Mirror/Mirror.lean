import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum

namespace Mirror
open Real
noncomputable section

/- y and t = y' / k, with b = k' / k. The derivative inputs are local. -/
theorem radial (y t dy dt k b : ℝ)
    (hy : dy = k*t) (ht : dt = -k*y-b*t) :
    y*dy+t*dt = -b*t^2 := by
  rw [hy,ht]
  ring

theorem angular (y t dy dt k b : ℝ)
    (hy : dy = k*t) (ht : dt = -k*y-b*t) :
    t*dy-y*dt = k*(y^2+t^2) + b*y*t := by
  rw [hy,ht]
  ring

theorem integral_identity (x k dk dθ : ℝ)
    (hk : k ≠ 0) (hp : dθ = k + dk/(2*k)*sin (2*x)) :
    sin x ^ 2 - 1/2 + (2*dθ*cos (2*x)/k - sin (2*x)*dk/k^2)/4 =
      dk/(4*k^2)*sin (2*x)*(cos (2*x)-1) := by
  rw [hp,cos_two_mul',show sin x ^ 2 = 1 - cos x ^ 2 by linarith [sin_sq_add_cos_sq x]]
  field_simp
  ring

theorem relative_fringe (x y : ℝ) :
    |sin x + sin y| ≤ |x-y-π| := by
  have h := abs_sin_sub_sin_le x (y+π)
  rw [sin_add_pi, sub_neg_eq_add, ← sub_sub] at h
  exact h

theorem pair_cancellation (x y r s M d a : ℝ)
    (hs : 0 ≤ s) (hm : s ≤ M) (hd : |r-s| ≤ d)
    (ha : |x-y-π| ≤ a) :
    |r*sin x+s*sin y| ≤ M*a+d := by
  have bound := (relative_fringe x y).trans ha
  calc
    _ = |s*(sin x + sin y) + (r-s)*sin x| := by ring_nf
    _ ≤ |s*(sin x + sin y)| + |(r-s)*sin x| := abs_add_le _ _
    _ ≤ M*a+d := by
      rw [abs_mul,abs_mul,abs_of_nonneg hs]
      exact add_le_add (mul_le_mul hm bound (abs_nonneg _) (hs.trans hm))
        (le_trans (mul_le_mul_of_nonneg_left (abs_sin_le_one _) (abs_nonneg _))
          (by simpa using hd))

theorem mode_mass (n c p q : ℝ) (_hc : 0 < c) :
    n*p+c^2*(n/c)*q = n*(p+c*q) := by
  field_simp

theorem mode_lower (n c p q l f : ℝ)
    (hn : l ≤ n) (hl : 0 ≤ l) (hf : 0 ≤ f) (h1 : f ≤ 1)
    (hc : f ≤ c) (hp : 0 ≤ p) (hq : 0 ≤ q) (sum : p+q=1) :
    l*f ≤ n*(p+c*q) := by
  have aux : f ≤ p+c*q := by
    calc
      _ = f*(p+q) := by rw [sum,mul_one]
      _ ≤ _ := by nlinarith [mul_le_mul_of_nonneg_right h1 hp,
        mul_le_mul_of_nonneg_right hc hq]
  exact mul_le_mul hn aux hf (hl.trans hn)

theorem pair_variance (y z p q : ℝ) (h : p+q=1) :
    p*y^2+q*z^2 - (p*y-q*z)^2 = p*q*(y+z)^2 := by
  rw [show q=1-p by linarith]
  ring

theorem internal_loss (y z p q b : ℝ) (h : p+q=1) (hb : |y+z| ≤ b) :
    p*y^2+q*z^2 - (p*y-q*z)^2 ≤ b^2/4 := by
  rw [pair_variance _ _ _ _ h]
  have u : p*q ≤ 1/4 := by nlinarith [sq_nonneg (p-q),congrArg (fun x : ℝ => x^2) h]
  have v : (y+z)^2 ≤ b^2 := sq_le_sq' (abs_le.mp hb).1 (abs_le.mp hb).2
  linarith only [v,mul_le_mul_of_nonneg_right u (sq_nonneg (y+z))]

theorem correct (total outside wrong b c : ℝ)
    (ht : 0 < total) (ho : outside ≤ b*total) (hw : wrong ≤ c*total) :
    1-b-c ≤ (total-outside-wrong)/total := by
  rw [le_div_iff₀ ht]
  linarith

theorem mixture {ι : Type*} (s : Finset ι) (w f : ι → ℝ) (b : ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (h : ∑ i ∈ s, w i = 1)
    (hf : ∀ i ∈ s, b ≤ f i) :
    b ≤ ∑ i ∈ s, w i * f i := by
  calc
    _ = ∑ i ∈ s, w i*b := by rw [← Finset.sum_mul,h,one_mul]
    _ ≤ _ := Finset.sum_le_sum fun i hi =>
      mul_le_mul_of_nonneg_left (hf i hi) (hw i hi)

theorem dephased (p q : ℝ) (h : p+q=1) : p/2+q/2 = 1/2 := by linarith

theorem no_cross (E F δ : ℝ) (h : 2*δ ≠ F-E) : E+δ ≠ F-δ := by
  intro he
  exact h (by linarith)

end
end Mirror

#print axioms Mirror.radial
#print axioms Mirror.angular
#print axioms Mirror.integral_identity
#print axioms Mirror.relative_fringe
#print axioms Mirror.pair_cancellation
#print axioms Mirror.mode_mass
#print axioms Mirror.mode_lower
#print axioms Mirror.pair_variance
#print axioms Mirror.internal_loss
#print axioms Mirror.correct
#print axioms Mirror.mixture
#print axioms Mirror.dephased
#print axioms Mirror.no_cross
