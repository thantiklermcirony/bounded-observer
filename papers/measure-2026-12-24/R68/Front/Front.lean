import Mathlib.Analysis.Normed.Module.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Module
import Mathlib.Tactic.FieldSimp

/-!
Algebraic steps of the front argument. Operator domains, propagation,
quadrature and the integral error estimates are proved in README.md.
-/
namespace Front

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

theorem dressed_hop {α : Type*} (W U : Equiv.Perm α) (v : α) :
    (W.trans U).symm (U (W v)) = v := by
  exact (W.trans U).symm_apply_apply v

theorem undo_copy {α : Type*} (U : Equiv.Perm α) (Q : α → α)
    (h : ∀ x, Q (U x) = U (Q x)) (x : α) : U.symm (Q (U x)) = Q x := by
  rw [h, Equiv.symm_apply_apply]

/-- The two one-sided remainders at a hop, including a jump in slope. -/
theorem split_difference (d : ℝ) (hd : 0 < d) (a b c R L e f : E)
    (hp : a - b = d • R + e) (hm : b - c = d • L + f) :
    (2*d)⁻¹ • (a - c) - R =
      (2*d)⁻¹ • (e + f) + (2:ℝ)⁻¹ • (L - R) := by
  have h : a - c = e + f + d • (L - R) + (2*d) • R := by
    calc
      a - c = (a - b) + (b - c) := by abel
      _ = _ := by rw [hp, hm]; module
  rw [h, smul_add, smul_add, smul_smul, smul_smul, inv_mul_cancel₀ (by positivity),
    one_smul, show (2*d)⁻¹*d = (2:ℝ)⁻¹ by field_simp]
  abel

theorem hop_residual (d C J : ℝ) (hd : 0 < d) (e f v : E)
    (he : ‖e‖ ≤ d*d*C) (hf : ‖f‖ ≤ d*d*C) (hj : ‖v‖ ≤ J) :
    ‖(2*d)⁻¹ • (e + f) + (2:ℝ)⁻¹ • v‖ ≤ d*C + J/2 := by
  refine (norm_add_le _ _).trans ?_
  rw [norm_smul, norm_smul, Real.norm_of_nonneg (by positivity),
    Real.norm_of_nonneg (by positivity)]
  apply add_le_add
  · rw [inv_mul_le_iff₀ (by positivity : 0 < 2*d)]
    linarith [norm_add_le e f]
  · linarith

theorem overlap (a b e t : ℝ) (h : e = a + b - 2*t)
    (l u v : ℝ) (ha : l ≤ a) (hb : l ≤ b) (hu : a ≤ u) (hv : b ≤ u)
    (he : 0 ≤ e) (hf : e ≤ v) : l - v/2 ≤ t ∧ t ≤ u := by
  constructor <;> linarith

theorem decision (P : E →ₗ[ℝ] E) (h : ∀ z, ‖P z‖ ≤ ‖z‖)
    (u v : E) (err eta : ℝ) (he : ‖u-v‖ ≤ err) (hp : ‖P v‖ ≤ eta) :
    ‖P u‖ ^ 2 ≤ (err + eta) ^ 2 := by
  have hs : ‖P u‖ ≤ err + eta := by
    have ha := (h (u-v)).trans he
    rw [map_sub] at ha
    linarith [norm_le_norm_sub_add (P u) (P v)]
  exact pow_le_pow_left₀ (norm_nonneg _) hs 2

theorem transfer (P : E →ₗ[ℝ] E) (h : ∀ z, ‖P z‖ ≤ ‖z‖)
    (u v : E) (err amp : ℝ) (he : ‖u-v‖ ≤ err) (hp : amp ≤ ‖P v‖)
    (hne : err ≤ amp) : (amp - err)^2 ≤ ‖P u‖^2 := by
  have ha := (h (u-v)).trans he
  rw [map_sub, norm_sub_rev] at ha
  apply pow_le_pow_left₀ (sub_nonneg.mpr hne)
  linarith [norm_le_norm_sub_add (P v) (P u)]

theorem rail_cost (d J t x stop miss : ℝ) (ht : 0 < t)
    (h0 : 0 < d) (h1 : stop*(1-miss)-miss ≤ x)
    (h2 : x - (-3/8) ≤ 2*d*J*t) :
    (stop + 3/8 - (1+stop)*miss)/(2*d*t) ≤ J := by
  rw [div_le_iff₀ (by positivity)]
  linarith

/-- Dimensionless cost in any positive generator with nearest-rail hopping.
    r is |Z|/J, a and b are Re Z/J and Im Z/J. Positivity under phase
    twists gives e = E/(2J) ≥ r+a. -/
theorem positive_rail_energy (r a b e c : ℝ) (hz : r^2 = a^2 + b^2)
    (hr : r ≤ 1) (ha : 0 ≤ r+a) (he : r+a ≤ e) (hc : c ≤ 1)
    (hv : c*(2-c) ≤ b^2) : c ≤ e := by
  by_contra! hl
  have hq : b^2 ≤ e*(2-e) := by
    calc
      b^2 = (r+a)*(2*r-(r+a)) := by linarith
      _ ≤ (r+a)*(2-(r+a)) := mul_le_mul_of_nonneg_left (by linarith) ha
      _ ≤ e*(2-e) := by
        have h := mul_nonneg (show 0 ≤ e-(r+a) by linarith)
          (show 0 ≤ 2-e-(r+a) by linarith)
        linarith
  have h := mul_pos (show 0 < c-e by linarith) (show 0 < 2-c-e by linarith)
  linarith

#print axioms dressed_hop
#print axioms undo_copy
#print axioms split_difference
#print axioms hop_residual
#print axioms overlap
#print axioms decision
#print axioms transfer
#print axioms rail_cost
#print axioms positive_rail_energy

end Front
