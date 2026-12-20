import Mathlib.LinearAlgebra.Basis.VectorSpace
import Mathlib.LinearAlgebra.Isomorphisms
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Finrank

/- The finite ranks in JointLaw.py and MatterInput.py are separate certificates.
Here the spaces of sources and metric derivatives are abstract. -/
namespace FieldLaw
section Local
variable {V W U : Type*} [AddCommGroup V] [AddCommGroup W] [AddCommGroup U]
  [Module ℝ V] [Module ℝ W] [Module ℝ U]

theorem beam_lift (D : W →ₗ[ℝ] U) (P : V →ₗ[ℝ] W)
    (supply : ∀ x, D x = 0 → ∃ y, P y = x) :
    D.ker ≤ P.range := by
  intro x h
  exact supply x (LinearMap.mem_ker.mp h)

theorem rank_balance [FiniteDimensional ℝ W] (D : W →ₗ[ℝ] U) (P : V →ₗ[ℝ] W)
    (supply : ∀ x, D x = 0 → ∃ y, P y = x)
    (cap : Module.finrank ℝ P.range ≤ Module.finrank ℝ D.ker) :
    P.range = D.ker := by
  exact (Submodule.eq_of_le_of_finrank_le (beam_lift D P supply) cap).symm

theorem no_metric_force (D : W →ₗ[ℝ] U) (P : V →ₗ[ℝ] W)
    (same : P.range = D.ker) (x : V) : D (P x) = 0 := by
  apply LinearMap.mem_ker.mp
  rw [← same]
  exact ⟨x,rfl⟩

theorem one_solution (D : W →ₗ[ℝ] U) (P : V →ₗ[ℝ] W)
    (noPush : ∀ x, D (P x) = 0) (light : W) (force : U)
    (accessible : ∃ x, D (P x + light) = force) :
    D light = force := by
  obtain ⟨x,hx⟩ := accessible
  rwa [map_add, noPush, zero_add] at hx

theorem reciprocal_symbol (A : V →ₗ[ℝ] W) (test : V → W → ℝ)
    (recip : ∀ u v, test u (A v) = test v (A u))
    (zero : ∀ v, test v 0 = 0) (z : V) (gauge : A z = 0) (u : V) :
    test z (A u) = 0 := by rw [recip, gauge, zero]

theorem wave_balance (P : V →ₗ[ℝ] W) (F : U →ₗ[ℝ] W) (J : V → U)
    (balance : ∀ h, P h = F (J h)) (h y : V) (quiet : J (h+y) = J h) :
    P y = 0 := by
  have g := balance (h+y)
  rw [map_add, quiet, ← balance] at g
  exact add_left_cancel (g.trans (add_zero _).symm)

theorem current_force (F : U →ₗ[ℝ] W) (inj : Function.Injective F)
    (j m : U) (c : ℝ) (eq : F j = c • F m) :
    j = c • m := by apply inj; rwa [map_smul]

theorem calibrate_one (A : V →ₗ[ℝ] W) (B : V →ₗ[ℝ] ℝ) (z : V)
    (h : A z = 0) (hz : B z = 1)
    (unique : ∀ y, A y = 0 → B y = 0 → y = 0)
    (x : V) (hx : A x = 0) : x = B x • z := by
  apply sub_eq_zero.mp
  apply unique
  · rw [map_sub, map_smul, hx, h, smul_zero, sub_zero]
  · rw [map_sub, map_smul, hz, smul_eq_mul, mul_one, sub_self]
end Local

section Hessian
variable {V : Type*}

/-- Two independent entries of the field Hessian suffice to exclude variation
of the multiplier. T represents a symmetric third derivative of the energy. -/
theorem fixed_scale (P : V → V → ℝ) (T : V → V → V → ℝ)
    (d : V → ℝ) (a b : V) (ha : P a a = 1) (hb : P b b = 1) (h : P a b = 0)
    (sym : ∀ i j k, T i j k = T j i k)
    (law : ∀ i j k, T i j k = d i * P j k) : ∀ x, d x = 0 := by
  have e := sym a b b
  rw [law, law, hb, h, mul_one, mul_zero] at e
  intro x
  have f := sym x a a
  rwa [law, law, ha, e, mul_one, zero_mul] at f

theorem recover_affine {W : Type*} [AddCommGroup W] [Module ℝ W]
    (R A Z : W) (c : ℝ) (eq : R-c • Z=A) : R = A+c • Z :=
  (sub_eq_iff_eq_add.mp eq)

theorem hessian_margin (e r w s h : ℝ)
    (m : r ≤ 18*e) (a : w ≤ 2*r) (b : s ≤ 10*w)
    (d : h ≤ r+2*s) : h ≤ 738*e := by linarith
end Hessian


section Reach
/-- Work on a parallelogram for a linear response. The two orientations
must both have nonnegative work in a passive reversible test. -/
theorem work_symmetry (xx xy yx yy : ℝ)
    (forward : 0 ≤ xx/2 + xy + yy/2 - yx - xx/2 - yy/2)
    (reverse : 0 ≤ yy/2 + yx + xx/2 - xy - yy/2 - xx/2) :
    xy = yx := by linarith

theorem rest_forbidden (n b w : ℝ)
    (h : ∀ v : ℝ, -1 < v → v < 1 → 0 < w*(1-v*n))
    (hn : 1 < n) (hb : b*n=1) (hpos : 0 < b) : False := by
  have hb1 : b < 1 := by
    have z := mul_lt_mul_of_pos_left hn hpos
    rw [hb, mul_one] at z
    exact z
  have hneg : -1 < b := by linarith
  have z := h b hneg hb1
  rw [hb,sub_self,mul_zero] at z
  exact lt_irrefl _ z

theorem chase_bound (p C w : ℝ)
    (h : ∀ t : ℝ, 0 < t → t ≤ 1 → |p| ≤ C * (t*w)) :
    p = 0 := by
  by_contra ne
  have hp := abs_pos.mpr ne
  have m := h 1 (by norm_num) le_rfl
  rw [one_mul] at m
  have a : 0 < C*w := lt_of_lt_of_le hp m
  let t := |p| / (2*(C*w))
  have hz : 0 < 2*(C*w) := by linarith
  have tp : 0 < t := div_pos hp hz
  have small : t ≤ 1 := (div_le_iff₀ hz).mpr (by linarith)
  have k := h t tp small
  have j : t*(2*(C*w)) = |p| := div_mul_cancel₀ _ hz.ne'
  linarith

theorem axial_loss (a k x : ℝ) (h : k ≠ 0) (g : x ≠ 0)
    (e : a*k*x = 0) : a = 0 :=
  (mul_eq_zero.mp ((mul_eq_zero.mp e).resolve_right g)).resolve_right h
end Reach

end FieldLaw
