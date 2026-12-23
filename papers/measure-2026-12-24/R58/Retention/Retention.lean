import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Algebra and inequalities for the finite retention estimate.
The Green function, propagation, counting and integral arguments are
analytic inputs, as specified in README.md.
-/
namespace RetainedField

/-- Coefficient of H'' after clearing 16 s^2 t^4. -/
theorem wave_symbol (t s r : ℝ) :
    (t^2 - s^2 + r^2)^2 - 4*t^2*r^2 =
      ((t-s)^2-r^2)*((t+s)^2-r^2) := by
  ring

/-- Coefficient of H' after clearing 2 s t^3. -/
theorem wave_drift (t s r : ℝ) :
    s^2-r^2+t^2 = 2*s*t + ((t-s)^2-r^2) := by
  ring

/-- The ODE integrand is one complete angle derivative after clearing
4 (1 + z y)^(5/2), where y = sin(theta)^2. -/
theorem angular_ode (z y : ℝ) :
    3*z*(1+z)*y^2 - 2*(1+2*z)*y*(1+z*y) + (1+z*y)^2 =
      (1-2*y)*(1+z*y) - 3*z*y*(1-y) := by
  ring

/-- Pointwise bounds on the integrand of the line kernel. -/
theorem cone_bounds {t s r y : ℝ} (hs : 0 < s) (ht : s ≤ t)
    (hr : r^2 ≤ (t-s)^2) (hy : 0 ≤ y) (hy' : y ≤ 1) :
    s/(t+s) ≤ s/Real.sqrt (4*t*s + ((t-s)^2-r^2)*y) ∧
    s/Real.sqrt (4*t*s + ((t-s)^2-r^2)*y) ≤ s/Real.sqrt (4*t*s) := by
  have hp : 0 < 4*t*s := mul_pos (mul_pos (by norm_num) (hs.trans_le ht)) hs
  have hn : 0 ≤ (t-s)^2-r^2 := sub_nonneg.mpr hr
  have hbot : 4*t*s ≤ 4*t*s+((t-s)^2-r^2)*y :=
    le_add_of_nonneg_right (mul_nonneg hn hy)
  have htop : 4*t*s+((t-s)^2-r^2)*y ≤ (t+s)^2 := by
    nlinarith [mul_nonneg hn (sub_nonneg.mpr hy'),sq_nonneg r]
  constructor
  · exact div_le_div_of_nonneg_left hs.le (Real.sqrt_pos.mpr (hp.trans_le hbot))
      ((Real.sqrt_le_left (by linarith)).mpr htop)
  · exact div_le_div_of_nonneg_left hs.le (Real.sqrt_pos.mpr hp) (Real.sqrt_le_sqrt hbot)

/-- If an image has arrived and the count is at least the interval length
minus one, then the total lower bound per unit charge is time independent. -/
theorem image_floor {t b s n : ℝ} (hs : 0 < s) (ht : s ≤ t) (hb : s ≤ b)
    (hn : 1 ≤ n) (hc : 2*(t-s) ≤ n+1) :
    1/(1+2*b) ≤ n/(t+s) := by
  apply (div_le_div_iff₀ (by linarith) (by linarith)).mpr
  nlinarith [mul_nonneg (sub_nonneg.mpr hn) (hs.trans_le hb).le]

/-- Upper per-charge bound on the early interval, including arbitrary
arrival positions and either sign of the error source. -/
theorem early_kernel {t s n : ℝ} (ha : (123:ℝ)/100 ≤ s) (ht : s ≤ t)
    (hend : t ≤ 3) (hn : n ≤ 2*(t-s)+1) :
    n/(2*Real.sqrt (s*t)) ≤ 6/5 := by
  have h : 0 < s := by linarith
  have ht' := h.trans_le ht
  have hl : 16/25*t ≤ Real.sqrt (s*t) := by
    apply Real.le_sqrt_of_sq_le
    have he : (16/25:ℝ)^2*t ≤ s := by linarith
    nlinarith [mul_le_mul_of_nonneg_right he ht'.le]
  apply (div_le_iff₀ (mul_pos (by norm_num) (Real.sqrt_pos.mpr (mul_pos h ht')))).mpr
  linarith

/-- Robustness in the finite initial interval. M is nominal positive
charge, E is weighted absolute contamination and x is the signed read. -/
theorem early_margin {M E x : ℝ} (hM : 0 ≤ M) (he : E ≤ M/20)
    (hx : M/(1+2*(127/100)) - E*(6/5) ≤ x) : 11/50*M ≤ x := by
  norm_num at hx
  linarith

/-- Late-time bound after log and square-root estimates. -/
theorem late_margin {M E x L : ℝ} (hM : 0 ≤ M) (he : E ≤ M/20)
    (hl : 81/100 ≤ L)
    (hx : M*(L-521/1000)-E*(L+1/30+521/1000) ≤ x) : 11/50*M ≤ x := by
  have he' := mul_le_mul_of_nonneg_right he (show 0 ≤ L+1/30+521/1000 by linarith)
  nlinarith [mul_le_mul_of_nonneg_left hl hM]

/-- Remaining signed margin exceeds the saturated selector threshold. -/
theorem selector {M x e : ℝ} (hM : 246/100000000 ≤ M) (hx : 11/50*M ≤ x)
    (he : |e| ≤ 4/100000000) : 5/10000000 < x+e := by
  linarith [(abs_le.mp he).1]

#print axioms wave_symbol
#print axioms wave_drift
#print axioms angular_ode
#print axioms cone_bounds
#print axioms image_floor
#print axioms early_kernel
#print axioms early_margin
#print axioms late_margin
#print axioms selector

end RetainedField
