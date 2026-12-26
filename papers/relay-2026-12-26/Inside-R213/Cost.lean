import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace Cost213
noncomputable section

open Set Real

variable {b E F c X Y V d t K : ℝ}

def rate (c E b : ℝ) := 256*c*E/(b*√b)

-- X, Y and V are the nonnegative norms of the drive, receiver and its velocity.
theorem energy_bound (hb : 0 < b) (he : 0 ≤ E) (hf : 0 ≤ F) (hc : 0 ≤ c)
    (hx : X ∈ Icc 0 (4*√(2*E/b))) (hy : Y ∈ Icc 0 (4*√(2*F/b)))
    (hv : V ∈ Icc 0 (√(2*F))) (hd : |d| ≤ c*X^2*Y*V) : |d| ≤ rate c E b * F := by
  have h1 : c*X^2 ≤ c*(4*√(2*E/b))^2 :=
    mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hx.1 hx.2 2) hc
  have h2 := mul_le_mul h1 hy.2 hy.1 (by positivity)
  refine hd.trans ((mul_le_mul h2 hv.2 hv.1 (by positivity)).trans_eq ?_)
  rw [mul_pow, sq_sqrt (by positivity : 0 ≤ 2*E/b), sqrt_div (by positivity : 0 ≤ 2*F)]
  unfold rate
  have hr : 0 < √b := sqrt_pos.mpr hb
  field_simp
  nlinarith only [congrArg (fun z : ℝ => c*E*z) (sq_sqrt (by positivity : 0 ≤ 2*F))]

theorem gronwall {f g : ℝ → ℝ} (ht : 0 ≤ t) (hf : ContinuousOn f (Icc 0 t))
    (hd : ∀ s ∈ Ioo 0 t, HasDerivAt f (g s) s)
    (hk : ∀ s ∈ Ioo 0 t, g s ≤ K*f s) :
    f t ≤ f 0 * exp (K*t) := by
  have h : AntitoneOn (fun s => f s * exp (-K*s)) (Icc 0 t) := by
    apply antitoneOn_of_hasDerivWithinAt_nonpos (convex_Icc 0 t)
      (f' := fun s => g s * exp (-K*s) + f s * (exp (-K*s)*(-K)))
    · have hlin : Continuous (fun s : ℝ => -K*s) := continuous_const.mul continuous_id
      exact hf.mul (Real.continuous_exp.comp hlin).continuousOn
    · rw [interior_Icc]
      intro s hs
      have hl : HasDerivAt (fun u : ℝ => -K*u) (-K) s := by
        simpa using (hasDerivAt_id' s).const_mul (-K)
      exact ((hd s hs).mul hl.exp).hasDerivWithinAt
    · rw [interior_Icc]
      intro s hs
      linarith only [mul_le_mul_of_nonneg_right (hk s hs) (exp_pos (-K*s)).le]
  have h1 := h (left_mem_Icc.mpr ht) (right_mem_Icc.mpr ht) ht
  apply (div_le_iff₀ (exp_pos (K*t))).mp
  simpa only [neg_mul, exp_neg, ← div_eq_mul_inv, mul_zero, exp_zero, div_one, inv_one, mul_one]
    using (show f t * exp (-K*t) ≤ f 0 * exp (-K*0) from h1)

theorem energy_evolution {f g : ℝ → ℝ} (ht : 0 ≤ t) (hb : 0 < b) (he : 0 ≤ E)
    (hc : 0 ≤ c) (hf : ContinuousOn f (Icc 0 t))
    (hd : ∀ s ∈ Ioo 0 t, HasDerivAt f (g s) s)
    (hn : ∀ s ∈ Ioo 0 t, 0 ≤ f s ∧ ∃ x y v : ℝ,
      x ∈ Icc 0 (4*√(2*E/b)) ∧ y ∈ Icc 0 (4*√(2*f s/b)) ∧
      v ∈ Icc 0 (√(2*f s)) ∧ |g s| ≤ c*x^2*y*v) :
    f t ≤ f 0 * exp (rate c E b * t) := by
  apply gronwall ht hf hd
  intro s hs
  obtain ⟨hfs, x, y, v, hx, hy, hv, h⟩ := hn s hs
  exact (le_abs_self _).trans (energy_bound hb he hfs hc hx hy hv h)

theorem minimum_cost {G u v : ℝ} (hb : 0 < b) (hu : 0 < u) (hg : 0 < G)
    (hgain : G*u ≤ v) (hcap : v ≤ u * exp (rate c E b * t)) :
    b*√b*log G ≤ 256*c*E*t := by
  have h1 := hgain.trans hcap
  rw [mul_comm G] at h1
  have h2 := (Real.log_le_iff_le_exp hg).mpr (le_of_mul_le_mul_left h1 hu)
  unfold rate at h2
  rw [div_mul_eq_mul_div] at h2
  rw [mul_comm (b*√b)]
  exact (le_div_iff₀ (by positivity : 0 < b*√b)).mp h2

theorem record_margin {A A' S p n r : ℝ} (ha : 0 < A) (ha' : A' ≤ 11/10*A)
    (hs : 9/10*A ≤ S) (hp : p ≤ 1/10*A) (hn : n ≤ 1/2*A') (hr : r ≤ 1/10*A) :
    0 < 3/20*A ∧ 3/20*A ≤ S - p - n - r := by
  constructor <;> linarith

end
end Cost213

#print axioms Cost213.energy_bound
#print axioms Cost213.gronwall
#print axioms Cost213.energy_evolution
#print axioms Cost213.minimum_cost
#print axioms Cost213.record_margin
