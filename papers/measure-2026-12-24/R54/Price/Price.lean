import Mathlib.Analysis.Convex.Deriv
import Mathlib.Analysis.Convex.SpecificFunctions.Deriv
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-!
The sequential Gaussian contrast optimization. The normalized sender cost
is the sender exponent multiplied by the squared overlap coefficient.
-/

namespace SequentialPrice
noncomputable section
open Real Set

def loss (x : ℝ) : ℝ := x * cos x / (2 * sin x)
def target (x : ℝ) : ℝ := exp (-loss x) * sin x
def price (x : ℝ) : ℝ := x^2 / (4 * loss x)
def feasible (r a h d : ℝ) : Prop :=
  0 ≤ a ∧ d^2 ≤ 4*a*h ∧ r ≤ exp (-a) * |sin d|

variable {x y d a h r : ℝ}

theorem pos_sin (hx : x ∈ Ioo 0 (π/2)) : 0 < sin x :=
  sin_pos_of_pos_of_lt_pi hx.1 (by linarith [hx.2, pi_pos])

theorem pos_cos (hx : x ∈ Ioo 0 (π/2)) : 0 < cos x :=
  cos_pos_of_mem_Ioo ⟨by linarith [hx.1, pi_pos], hx.2⟩

theorem pos_loss (hx : x ∈ Ioo 0 (π/2)) : 0 < loss x :=
  div_pos (mul_pos hx.1 (pos_cos hx)) (mul_pos zero_lt_two (pos_sin hx))

theorem loss_eq (hx : x ∈ Ioo 0 (π/2)) : 2 * sin x * loss x = x * cos x := by
  unfold loss
  exact mul_div_cancel₀ _ (mul_pos zero_lt_two (pos_sin hx)).ne'

theorem price_eq (hx : x ∈ Ioo 0 (π/2)) : 4 * loss x * price x = x^2 := by
  unfold price
  exact mul_div_cancel₀ _ (mul_pos (by norm_num) (pos_loss hx)).ne'

theorem sin_tangent (hx : x ∈ Ioo 0 (π/2)) (hy : y ∈ Icc 0 π) :
    sin y ≤ sin x + cos x * (y - x) := by
  have p : x ∈ Icc 0 π := ⟨hx.1.le, by linarith [hx.2, pi_pos]⟩
  have h := strictConcaveOn_sin_Icc.concaveOn
  rcases lt_trichotomy x y with hxy | rfl | hyx
  · have k := h.slope_le_of_hasDerivAt p hy hxy (hasDerivAt_sin x)
    rw [slope_def_field] at k
    linarith [(div_le_iff₀ (sub_pos.mpr hxy)).mp k]
  · simp
  · have k := h.le_slope_of_hasDerivAt hy p hyx (hasDerivAt_sin x)
    rw [slope_def_field] at k
    linarith [(le_div_iff₀ (sub_pos.mpr hyx)).mp k]

/-- The same tangent controls every later oscillation. -/
theorem global_tangent (hx : x ∈ Ioo 0 (π/2)) (d : ℝ) :
    |sin d| ≤ sin x + cos x * (|d| - x) := by
  by_cases h : |d| ≤ π / 2
  · have h' : |d| ≤ π := by linarith [pi_pos]
    rw [abs_sin_eq_sin_abs_of_abs_le_pi h']
    exact sin_tangent hx ⟨abs_nonneg d, h'⟩
  · have k := sin_tangent hx (show π/2 ∈ Icc 0 π from
      ⟨pi_div_two_pos.le, by linarith [pi_pos]⟩)
    rw [sin_pi_div_two] at k
    exact (abs_sin_le_one d).trans (k.trans (add_le_add_right
      (mul_le_mul_of_nonneg_left (by linarith) (pos_cos hx).le) _))

theorem attainable (hx : x ∈ Ioo 0 (π/2)) :
    feasible (target x) (loss x) (price x) x :=
  ⟨(pos_loss hx).le, (price_eq hx).symm.le, by rw [target, abs_of_pos (pos_sin hx)]⟩

/-- If a candidate reaches the target its excess normalized product must
cover the square of the phase mismatch. -/
theorem penalty (hx : x ∈ Ioo 0 (π/2)) (hfit : feasible (target x) a h d) :
    a * x^2 + loss x * (|d|-x)^2 ≤ 4 * a * loss x * h := by
  have hs := pos_sin hx
  have ha := hfit.2.2
  unfold target at ha
  have lower : exp (a - loss x) * sin x ≤ |sin d| := by
    have step := mul_le_mul_of_nonneg_left ha (exp_pos a).le
    rwa [← mul_assoc, ← mul_assoc, ← exp_add, ← exp_add, add_neg_cancel,
      exp_zero, one_mul, ← sub_eq_add_neg] at step
  have tang := (mul_le_mul_of_nonneg_right (add_one_le_exp (a-loss x)) hs.le).trans
    (lower.trans (global_tangent hx d))
  have hlin : a*x ≤ loss x * (2*|d|-x) := by
    apply le_of_mul_le_mul_left _ hs
    linarith only [mul_le_mul_of_nonneg_right tang hx.1.le,
      congrArg (fun z : ℝ => z * (|d|-x)) (loss_eq hx)]
  have hp := mul_le_mul_of_nonneg_left hfit.2.1 (pos_loss hx).le
  have sq := congrArg (fun z : ℝ => loss x * z) (sq_abs d)
  linarith only [mul_le_mul_of_nonneg_right hlin hx.1.le, hp, sq]

theorem receiver_pos (hx : x ∈ Ioo 0 (π/2)) (hfit : feasible (target x) a h d) :
    0 < a := by
  rcases hfit.1.eq_or_lt with e | p
  · subst a
    have hd : d = 0 := by nlinarith [hfit.2.1]
    have bad := hfit.2.2
    simp only [hd, sin_zero, abs_zero, mul_zero, target] at bad
    exact False.elim ((mul_pos (exp_pos _) (pos_sin hx)).not_ge bad)
  · exact p

theorem optimal (hx : x ∈ Ioo 0 (π/2)) (hfit : feasible (target x) a h d) :
    price x ≤ h := by
  apply le_of_mul_le_mul_left _ (receiver_pos hx hfit)
  apply le_of_mul_le_mul_left _ (mul_pos (show (0 : ℝ) < 4 by norm_num) (pos_loss hx))
  linarith only [penalty hx hfit, mul_nonneg (pos_loss hx).le (sq_nonneg (|d|-x)),
    congrArg (fun z : ℝ => a*z) (price_eq hx)]

theorem optimal_phase (hx : x ∈ Ioo 0 (π/2))
    (hfit : feasible (target x) a (price x) d) : |d| = x := by
  have hsq : (|d|-x)^2 ≤ 0 := by
    apply le_of_mul_le_mul_left _ (pos_loss hx)
    linarith only [penalty hx hfit, congrArg (fun z : ℝ => a*z) (price_eq hx)]
  nlinarith

theorem unique_phase (hx : x ∈ Ioo 0 (π/2)) (hy : y ∈ Ioo 0 (π/2))
    (eq : target x = target y) : y = x := by
  have a := attainable hx
  have b := attainable hy
  rw [eq] at a
  rw [← eq] at b
  have prices := le_antisymm (optimal hx b) (optimal hy a)
  rw [← prices] at b
  simpa only [abs_of_pos hy.1] using optimal_phase hx b

theorem phase_exists (hr : 0 < r) (hr' : r < 1) :
    ∃! x : ℝ, x ∈ Ioo 0 (π/2) ∧ target x = r := by
  let b := min (r/2) (π/4)
  have hb : b ∈ Ioo 0 (π/2) := by
    unfold b
    exact ⟨lt_min (by linarith) (by linarith [pi_pos]),
      lt_of_le_of_lt (min_le_right _ _) (by linarith [pi_pos])⟩
  have small : target b < r := by
    have expbound : exp (-loss b) ≤ 1 := exp_le_one_iff.mpr (by linarith [pos_loss hb])
    have h := mul_le_mul_of_nonneg_right expbound (pos_sin hb).le
    have br : b ≤ r/2 := min_le_left _ _
    unfold target
    linarith [sin_lt hb.1]
  have big : target (π/2) = 1 := by simp [target, loss]
  have hc : ContinuousOn target (Icc b (π/2)) := by
    have hden : ∀ s ∈ Icc b (π/2), 2 * sin s ≠ 0 := by
      intro s hs
      exact (mul_pos zero_lt_two (sin_pos_of_pos_of_lt_pi (hb.1.trans_le hs.1)
        (by linarith [hs.2, pi_pos]))).ne'
    unfold target loss
    exact (((continuousOn_id.mul continuous_cos.continuousOn).div
      (continuousOn_const.mul continuous_sin.continuousOn) hden).neg.rexp).mul
        continuous_sin.continuousOn
  obtain ⟨x, hx, eq⟩ := intermediate_value_Icc hb.2.le hc
    (show r ∈ Icc (target b) (target (π/2)) from ⟨small.le, by linarith⟩)
  have hxi : x ∈ Ioo 0 (π/2) := by
    refine ⟨hb.1.trans_le hx.1, lt_of_le_of_ne hx.2 ?_⟩
    intro he
    rw [he, big] at eq
    exact hr'.ne eq.symm
  exact ⟨x, ⟨hxi, eq⟩, fun y hy => unique_phase hxi hy.1 (eq.trans hy.2.symm)⟩

theorem minimum (hx : x ∈ Ioo 0 (π/2)) :
    IsLeast {h : ℝ | ∃ a d, feasible (target x) a h d} (price x) := by
  exact ⟨⟨_, _, attainable hx⟩, by rintro h ⟨a, d, hh⟩; exact optimal hx hh⟩

theorem optimal_loss (hx : x ∈ Ioo 0 (π/2))
    (hfit : feasible (target x) a (price x) d) : a = loss x := by
  have hphase := optimal_phase hx hfit
  have hs : |sin d| = sin x := by
    rw [abs_sin_eq_sin_abs_of_abs_le_pi (by linarith [hx.2, pi_pos] : |d| ≤ π), hphase]
  have hsig := hfit.2.2
  rw [hs, target] at hsig
  have hh : 0 < price x := div_pos (pow_pos hx.1 2) (mul_pos (by norm_num) (pos_loss hx))
  apply le_antisymm
  · exact neg_le_neg_iff.mp (exp_le_exp.mp (le_of_mul_le_mul_right hsig (pos_sin hx)))
  · apply le_of_mul_le_mul_right _ hh
    have hsq := sq_abs d
    rw [hphase] at hsq
    linarith only [hsq, price_eq hx, hfit.2.1]

#print axioms pos_sin
#print axioms pos_cos
#print axioms pos_loss
#print axioms loss_eq
#print axioms price_eq
#print axioms sin_tangent
#print axioms global_tangent
#print axioms attainable
#print axioms penalty
#print axioms receiver_pos
#print axioms optimal
#print axioms optimal_phase
#print axioms unique_phase
#print axioms phase_exists
#print axioms minimum
#print axioms optimal_loss

end
end SequentialPrice
