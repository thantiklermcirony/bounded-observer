import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Algebra behind the two-speed tidal sampler. The finite differences,
tensor identities and eigenvalue minimax principle are written proofs.
-/
noncomputable section
namespace SurfaceMeter

theorem opposite {u z Q cross b : ℝ} (hb : b < 1) :
    ((u + z*Q + cross)/(1-b) + (u + z*Q - cross)/(1-b))/2 =
      (u + z*Q)/(1-b) := by
  field_simp
  ring

theorem calibration {u z Q f h b : ℝ}
    (hf : (1-b)*f = u+z*Q) (hh : (1-b/2)*h = u+z*Q/2) :
    f - 2*h + u = b * (f-h) := by
  linarith

theorem fallback {u z Q f h b : ℝ} (hu : 0 ≤ u) (hz : 0 < z)
    (hq : 0 ≤ Q) (hb : 0 ≤ b) (hb' : b < 1)
    (hf : (1-b)*f = u+z*Q) (hh : (1-b/2)*h = u+z*Q/2) :
    z * Q ≤ 2 * (f-h) := by
  have h0 : 0 ≤ f := by
    by_contra! hc
    linarith [mul_neg_of_pos_of_neg (sub_pos.mpr hb') hc, mul_nonneg hz.le hq]
  have hd : 0 ≤ f - h := by
    by_contra! hc
    have hn := mul_neg_of_pos_of_neg (show 0 < 2 - b by linarith) hc
    nlinarith only [hf, hh, hn, mul_nonneg hb h0, mul_nonneg hz.le hq]
  nlinarith only [hf, hh, mul_nonneg hb hd, mul_nonneg hb h0]

theorem numerator_error {b d n e : ℝ} (hb : |b| ≤ 1)
    (hd : |d| ≤ 2*e) (hn : |n| ≤ 4*e) :
    |n - b*d| ≤ 6*e := by
  have hbd : |b*d| ≤ 2*e := by
    rw [abs_mul]
    exact le_trans (mul_le_of_le_one_left (abs_nonneg _) hb) hd
  linarith only [abs_sub n (b*d), hbd, hn]

theorem polarize (x y z : ℝ) :
    ((x+2*y+z)-(x-2*y+z))/4 = y := by ring

/-- Input bounds on unit-vector quadratic forms give a uniform
generalized Rayleigh quotient error. -/
theorem pencil {p q u v a e f T : ℝ}
    (ha : 0 < a) (hq : a ≤ q) (hv : 0 < v) (hp : |p-u| ≤ e)
    (hd : |q-v| ≤ f) (ht : |u/v| ≤ T) :
    |p/q-u/v| ≤ (e + T*f)/a := by
  have hq' := lt_of_lt_of_le ha hq
  have he : |(u/v)*(q-v)| ≤ T*f := by
    rw [abs_mul]
    exact mul_le_mul ht hd (abs_nonneg _) (le_trans (abs_nonneg _) ht)
  have hi : (p/q-u/v)*q = (p-u)-(u/v)*(q-v) := by
    field_simp
    ring
  apply (le_div_iff₀ ha).mpr
  calc
    _ ≤ |p/q-u/v| * q := mul_le_mul_of_nonneg_left hq (abs_nonneg _)
    _ = |(p-u)-(u/v)*(q-v)| := by rw [← hi, abs_mul, abs_of_pos hq']
    _ ≤ e + T*f := le_trans (abs_sub _ _) (add_le_add hp he)

theorem extreme_sum {a b err : ℝ} (ha : |a| ≤ err) (hb : |b| ≤ err) :
    |a+b| ≤ 2*err := by
  linarith only [ha, hb, abs_add_le a b]

#print axioms opposite
#print axioms calibration
#print axioms fallback
#print axioms numerator_error
#print axioms polarize
#print axioms pencil
#print axioms extreme_sum
end SurfaceMeter
