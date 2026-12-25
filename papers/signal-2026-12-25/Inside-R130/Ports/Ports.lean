import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Module.LinearMap.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace Ports

open Finset

-- The real part of the energy pairing on the underlying additive group.
structure Energy (E : Type*) [AddCommGroup E] where
  form : E → E → ℝ
  sym : ∀ x y, form x y = form y x
  sub : ∀ x y z, form (x-y) z = form x z - form y z
  pos : ∀ x, 0 ≤ form x x
  sep : ∀ x, form x x = 0 → x = 0

section
variable {E : Type*} [AddCommGroup E] (q r : Energy E)

theorem square_expansion (x y : E) :
    q.form (x-y) (x-y) = q.form x x - 2 * q.form x y + q.form y y := by
  rw [q.sub, q.sym x (x-y), q.sym y (x-y), q.sub, q.sub, q.sym y x]
  ring

-- The load tensors and the two endpoint energies interpolate at m.
def gap (a b : ℝ) (l m u : E) : ℝ :=
  a * q.form l l + b * r.form u u - (a * q.form m m + b * r.form m m)

def balanced (a b : ℝ) (l m u : E) : Prop :=
  a * q.form l m + b * r.form u m = a * q.form m m + b * r.form m m

-- Test all three response equations against the middle solution.
theorem balance_from_load {V : Type*} [AddCommGroup V] [Module ℝ V]
    (a b : ℝ) (load : V →ₗ[ℝ] ℝ) (v w z : V) (l m u : E)
    (mix : a • v + b • z = w)
    (low : q.form l m = load v) (high : r.form u m = load z)
    (center : a * q.form m m + b * r.form m m = load w) :
    balanced q r a b l m u := by
  unfold balanced
  rw [low, high, center, ← mix, map_add, map_smul, map_smul, smul_eq_mul, smul_eq_mul]

theorem gap_identity {a b : ℝ} {l m u : E} (h : balanced q r a b l m u) :
    gap q r a b l m u = a * q.form (l-m) (l-m) + b * r.form (u-m) (u-m) := by
  unfold gap
  unfold balanced at h
  rw [square_expansion, square_expansion]
  linarith

theorem gap_nonnegative {a b : ℝ} (ha : 0 < a) (hb : 0 < b)
    {l m u : E} (h : balanced q r a b l m u) : 0 ≤ gap q r a b l m u := by
  rw [gap_identity q r h]
  exact add_nonneg (mul_nonneg ha.le (q.pos _)) (mul_nonneg hb.le (r.pos _))

theorem one_sided_bound {a b : ℝ} (ha : 0 < a) (hb : 0 < b)
    {l m u : E} (h : balanced q r a b l m u) {k sq : ℝ}
    (coercive : k * sq ≤ r.form (u-m) (u-m)) :
    b * (k * sq) ≤ gap q r a b l m u := by
  rw [gap_identity q r h]
  exact le_add_of_nonneg_of_le (mul_nonneg ha.le (q.pos _))
    (mul_le_mul_of_nonneg_left coercive hb.le)

theorem gap_rigid {a b : ℝ} (ha : 0 < a) (hb : 0 < b)
    {l m u : E} (h : balanced q r a b l m u) :
    gap q r a b l m u = 0 ↔ l = m ∧ u = m := by
  constructor
  · rw [gap_identity q r h]
    intro hz
    have hq := mul_nonneg ha.le (q.pos (l-m))
    have hr := mul_nonneg hb.le (r.pos (u-m))
    have hl : a * q.form (l-m) (l-m) = 0 := by linarith
    have hu : b * r.form (u-m) (u-m) = 0 := by linarith
    exact ⟨sub_eq_zero.mp (q.sep _ ((mul_eq_zero.mp hl).resolve_left ha.ne')),
      sub_eq_zero.mp (r.sep _ ((mul_eq_zero.mp hu).resolve_left hb.ne'))⟩
  · rintro ⟨rfl, rfl⟩
    exact sub_self _

theorem one_sum_test {ι : Type*} (s : Finset ι) {a b : ℝ} (ha : 0 < a) (hb : 0 < b)
    (l m u : ι → E) (h : ∀ i ∈ s, balanced q r a b (l i) (m i) (u i)) :
    (∑ i ∈ s, gap q r a b (l i) (m i) (u i)) = 0 ↔
      ∀ i ∈ s, l i = m i ∧ u i = m i := by
  have hn : ∀ i ∈ s, 0 ≤ gap q r a b (l i) (m i) (u i) :=
    fun i hi => gap_nonnegative q r ha hb (h i hi)
  rw [Finset.sum_eq_zero_iff_of_nonneg hn]
  exact forall_congr' fun i => forall_congr' fun hi => gap_rigid q r ha hb (h i hi)

end

-- Port and ambient spaces may differ. T is the central shifted operator,
-- Z is the adjoint port map in the application, and G is the proposed Gram.
section
variable {F V E : Type*} [Field F] [AddCommGroup V] [AddCommGroup E]
    [Module F V] [Module F E]

theorem recover_action (D : V →ₗ[F] E) (Z : E →ₗ[F] V) (T : E →ₗ[F] E)
    (K L G Y : V → V) (W : V → E) {h : F} (hh : h ≠ 0)
    (onto : Function.Surjective Y) (inv : ∀ z, L (G z) = z)
    (mix : ∀ v, K (Y v) + h • L (Y v) = v)
    (mid : ∀ v, T (W v) = D (K (Y v)))
    (up : ∀ v, T (W v) + h • W v = D v)
    (read : ∀ v, Z (W v) = Y v) (z : V) :
    Z (D z) = G z ∧ T (D z) = D (K (G z)) := by
  obtain ⟨v, hv⟩ := onto (G z)
  have hv' := mix v
  rw [hv, inv] at hv'
  have ht := mid v
  rw [hv] at ht
  have he := up v
  have hd : D v = D (K (G z)) + h • D z := by rw [← hv', map_add, map_smul]
  rw [ht, hd] at he
  have hc := add_left_cancel he
  have hw : W v = D z := by
    have hw' := congrArg (fun w : E => h⁻¹ • w) hc
    simpa [smul_smul, hh] using hw'
  rw [← hw, read, ht, hv]
  exact ⟨rfl, rfl⟩

end

-- A pass at two complete anchors permits a one-mode counterfeit.
theorem hidden_mode {x m u c : ℝ} (hx : x ≠ c) (hm : m ≠ c) (hu : u ≠ c) :
    -(1 / (x-c)) + 1 / (m-c) - (x-m) / ((m-c) * (u-c)) =
      -((x-m) * (x-u)) / ((x-c) * (m-c) * (u-c)) := by
  have h1 := sub_ne_zero.mpr hx
  have h2 := sub_ne_zero.mpr hm
  have h3 := sub_ne_zero.mpr hu
  field_simp
  ring

theorem blind_direction {F V : Type*} [Field F] [AddCommGroup V] [Module F V]
    (K : V → V) (row : V → F) (w b v : V) (s : F)
    (hw : K w = v) (h : row w = 0) : K w - (s * row w) • b = v := by
  simp [hw, h]

end Ports

#print axioms Ports.square_expansion
#print axioms Ports.balance_from_load
#print axioms Ports.gap_identity
#print axioms Ports.gap_nonnegative
#print axioms Ports.one_sided_bound
#print axioms Ports.gap_rigid
#print axioms Ports.one_sum_test
#print axioms Ports.recover_action
#print axioms Ports.hidden_mode
#print axioms Ports.blind_direction
