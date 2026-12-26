import Mathlib.Analysis.InnerProductSpace.Adjoint
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace Reversal
noncomputable section
open scoped InnerProductSpace

/- Work on the underlying real inner product space, including for a complex
   wave. The two equally sized blocks have been identified with V. The upper
   off-diagonal block T is the adjoint of the lower block C. -/
variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
variable {m E s t : ℝ}

theorem shell (hm : 0 < m) (he : 0 < E) (hs : 0 < s)
    (disp : E^2 = m^2 + s^2) (defT : t = s / (E + m)) :
    0 < t ∧ s / t = E + m ∧ 2 * E * t - s = t^2 * s ∧ E - m = t^2 * (E + m) := by
  have h : 0 < E + m := add_pos he hm
  subst t
  refine ⟨div_pos hs h, ?_, ?_, ?_⟩
  · field_simp
  · field_simp
    linarith only [disp, congrArg (fun a => a*s) disp]
  · field_simp
    linarith only [disp]

/- X and Y parametrize the two components of a k-dimensional measured
   eigenspace. The upper equation alone makes Y onto. Use sign = 1 or -1. -/
theorem measuredGraph [FiniteDimensional ℝ V]
    (hm : 0 < m) (he : 0 < E) (hs : 0 < s)
    (disp : E^2 = m^2 + s^2) (defT : t = s / (E + m))
    (sign : ℝ) (X Y T : V →ₗ[ℝ] V)
    (joint : ∀ z, X z = 0 → Y z = 0 → z = 0)
    (upper : ∀ z, m • X z + (sign*s) • T (Y z) = E • X z) :
    (∀ z, X z = (sign/t) • T (Y z)) ∧ Function.Surjective Y := by
  obtain ⟨ht,rat,_,rel⟩ := shell hm he hs disp defT
  have h : E - m = t*s := by rw [rel, ← rat]; field_simp
  have graph (z : V) : X z = (sign/t) • T (Y z) := by
    apply (smul_right_inj (r := E - m) (h.symm ▸ (mul_pos ht hs).ne')).mp
    rw [sub_smul, ← mul_smul, show (E-m)*(sign/t) = sign*s by rw [h]; field_simp]
    rw [← upper, add_comm, add_sub_cancel_right]
  refine ⟨graph, LinearMap.surjective_of_injective ?_⟩
  apply LinearMap.ker_eq_bot.mp
  apply LinearMap.ker_eq_bot'.mpr
  intro z hz
  exact joint z (by rw [graph, hz, map_zero, smul_zero]) hz

theorem cancel (hs : 0 < s) (F : V →ₗ[ℝ] V) (R : V → V)
    (plus : ∀ y, R y + s • F y = E • y)
    (minus : ∀ y, R y - s • F y = E • y) : F = 0 := by
  apply LinearMap.ext
  intro y
  have h := (plus y).trans (minus y).symm
  rw [sub_eq_add_neg] at h
  have e := add_left_cancel h
  have z : (s+s) • F y = 0 := by
    rw [add_smul]
    exact eq_neg_iff_add_eq_zero.mp e
  exact (smul_eq_zero.mp z).resolve_left (add_pos hs hs).ne'

theorem firstNorm (hs : 0 < s) (he : 0 < E) (ht : 0 < t)
    (rel : 2 * E * t - s = t^2 * s) (T : V →ₗ[ℝ] V)
    (flow : ∀ y, 2/t * ‖T y‖^2 = s/E * (‖y‖^2 + ‖T y‖^2/t^2)) :
    ∀ y, ‖T y‖ = ‖y‖ := by
  intro y
  have h := flow y
  field_simp at h
  apply (sq_eq_sq₀ (norm_nonneg _) (norm_nonneg _)).mp
  apply mul_left_cancel₀ (mul_pos (sq_pos_of_pos ht) hs).ne'
  linarith only [h, congrArg (fun a => a * ‖T y‖^2) rel]

theorem bothInverses [FiniteDimensional ℝ V] (C T : V →ₗ[ℝ] V)
    (adj : ∀ x y, ⟪C x, y⟫_ℝ = ⟪x, T y⟫_ℝ)
    (iso : ∀ y, ‖T y‖ = ‖y‖) :
    (∀ y, C (T y) = y) ∧ (∀ x, T (C x) = x) := by
  have left (x : V) : C (T x) = x := by
    apply ext_inner_right ℝ
    intro y
    rw [adj]
    have h := congrArg (fun a : ℝ => a^2) (iso (x+y))
    change ‖T (x+y)‖^2 = ‖x+y‖^2 at h
    rw [map_add, norm_add_sq_real, norm_add_sq_real x y, iso x, iso y] at h
    linarith only [h]
  have inj : Function.Injective T := Function.LeftInverse.injective left
  refine ⟨left, ?_⟩
  intro x
  obtain ⟨y, rfl⟩ := LinearMap.surjective_of_injective inj x
  rw [left]

theorem firstAxis [FiniteDimensional ℝ V]
    (hm : 0 < m) (he : 0 < E) (hs : 0 < s)
    (disp : E^2 = m^2 + s^2) (defT : t = s / (E + m))
    (C T D F : V →ₗ[ℝ] V)
    (adj : ∀ x y, ⟪C x, y⟫_ℝ = ⟪x, T y⟫_ℝ)
    (plus : ∀ y, D y + (s/t) • C (T y) + s • F y = E • y)
    (minus : ∀ y, D y + (s/t) • C (T y) - s • F y = E • y)
    (flow : ∀ y, 2/t * ‖T y‖^2 + ⟪y, F y⟫_ℝ = s/E * (‖y‖^2 + ‖T y‖^2/t^2)) :
    F = 0 ∧ (∀ y, ‖T y‖ = ‖y‖) ∧ (∀ y, C (T y) = y) ∧ (∀ x, T (C x) = x) ∧
    D = (-m) • LinearMap.id := by
  obtain ⟨ht, rat, rel, _⟩ := shell hm he hs disp defT
  have off := cancel hs F (fun y => D y + (s/t) • C (T y)) plus minus
  have iso := firstNorm hs he ht rel T (by simpa [off] using flow)
  obtain ⟨left,right⟩ := bothInverses C T adj iso
  refine ⟨off, iso, left, right, ?_⟩
  apply LinearMap.ext
  intro y
  have h := plus y
  rw [off, LinearMap.zero_apply, smul_zero, add_zero, left, rat] at h
  rw [LinearMap.smul_apply, LinearMap.id_apply, ← show E - (E+m) = -m by ring, sub_smul]
  exact eq_sub_of_add_eq h

/- After the first reversal the measured mass expectation fixes the other
   upper blocks without a second negative momentum. -/
theorem otherAxis [FiniteDimensional ℝ V]
    (hm : 0 < m) (he : 0 < E) (hs : 0 < s)
    (disp : E^2 = m^2 + s^2) (defT : t = s / (E + m))
    (C T D F : V →ₗ[ℝ] V)
    (adj : ∀ x y, ⟪C x, y⟫_ℝ = ⟪x, T y⟫_ℝ)
    (mass : D = (-m) • LinearMap.id)
    (plus : ∀ y, D y + (s/t) • C (T y) + s • F y = E • y)
    (mean : ∀ y, m * (‖T y‖^2/t^2 - ‖y‖^2) = m^2/E * (‖T y‖^2/t^2 + ‖y‖^2)) :
    F = 0 ∧ (∀ y, ‖T y‖ = ‖y‖) ∧ (∀ y, C (T y) = y) ∧ (∀ x, T (C x) = x) := by
  obtain ⟨ht,rat,_,rel⟩ := shell hm he hs disp defT
  have iso (y : V) : ‖T y‖ = ‖y‖ := by
    have h := mean y
    field_simp at h
    apply (sq_eq_sq₀ (norm_nonneg _) (norm_nonneg _)).mp
    apply mul_left_cancel₀ (mul_pos (sq_pos_of_pos ht) (add_pos he hm)).ne'
    linarith only [h, congrArg (fun a => a * ‖T y‖^2) rel]
  obtain ⟨left,right⟩ := bothInverses C T adj iso
  refine ⟨?_, iso, left, right⟩
  apply LinearMap.ext
  intro y
  have h := plus y
  rw [mass, LinearMap.smul_apply, LinearMap.id_apply, left, rat,
    ← add_smul, show -m + (E+m) = E by ring] at h
  exact (smul_eq_zero.mp (add_left_cancel (h.trans (add_zero _).symm))).resolve_left hs.ne'

/- The off-axis current gives orthogonality on the diagonal. Polarize on
   the lower block and transport the resulting identity to the upper. -/
theorem mixed (C T R S : V →ₗ[ℝ] V)
    (adjC : ∀ x y, ⟪C x, y⟫_ℝ = ⟪x, T y⟫_ℝ)
    (adjR : ∀ x y, ⟪R x, y⟫_ℝ = ⟪x, S y⟫_ℝ)
    (right : ∀ x, T (C x) = x)
    (zeroCurrent : ∀ y, ⟪T y, S y⟫_ℝ = 0) :
    (∀ y, C (S y) + R (T y) = 0) ∧ (∀ x, T (R x) + S (C x) = 0) := by
  have lower (y : V) : C (S y) + R (T y) = 0 := by
    apply ext_inner_right ℝ
    intro z
    rw [inner_add_left, adjC, adjR, inner_zero_left, real_inner_comm (T z) (S y)]
    have h := zeroCurrent (z+y)
    rw [map_add, map_add, inner_add_left, inner_add_right, inner_add_right,
      zeroCurrent, zeroCurrent] at h
    linarith only [h]
  refine ⟨lower, ?_⟩
  intro x
  have h := congrArg T (lower (C x))
  rw [map_add, right, right, map_zero, add_comm] at h
  exact h

end

end Reversal

#print axioms Reversal.shell
#print axioms Reversal.measuredGraph
#print axioms Reversal.cancel
#print axioms Reversal.firstNorm
#print axioms Reversal.bothInverses
#print axioms Reversal.firstAxis
#print axioms Reversal.otherAxis
#print axioms Reversal.mixed
