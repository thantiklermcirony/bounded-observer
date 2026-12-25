import Mathlib.Data.Fintype.Option
import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith

namespace Recoil
open Finset

/-- Centred momentum for reader B minus its calibration on the two standards of A. -/
noncomputable def defect (a γ z e p E P : ℝ) : ℝ :=
    (P-z*E) - a*(p-z*e) + γ*e

theorem add (a γ z e p E P f q F Q : ℝ) :
    defect a γ z (e+f) (p+q) (E+F) (P+Q) =
    defect a γ z e p E P + defect a γ z f q F Q := by
  unfold defect
  ring

theorem calibrate (h k L R z e : ℝ) (hh : 0<h) (hk : 0<k) :
    let a := (h*L+k*R)/(h+k)
    let γ := h*k*(L-R)/(h+k)
    defect a γ z e ((z-h)*e) (L*e) ((z-h)*(L*e)) = 0 ∧
    defect a γ z e ((z+k)*e) (R*e) ((z+k)*(R*e)) = 0 := by
  dsimp [defect]
  constructor <;> field_simp <;> ring

theorem middle (a γ z e E : ℝ) : defect a γ z e (z*e) E (z*E) = γ*e := by
  unfold defect
  ring

theorem cost (h k L R : ℝ) (hh : 0<h) (hk : 0<k) (hLR : R<L) :
    0 < h*k*(L-R)/(h+k) := by
  have : 0 < L-R := by linarith
  positivity

theorem equalGain (h k L R : ℝ) (hh : 0<h) (hk : 0<k)
    (free : h*k*(L-R)/(h+k) = 0) : L = R := by
  have h1 : h*k*(L-R)=0 := (div_eq_zero_iff.mp free).resolve_right (by positivity)
  exact sub_eq_zero.mp ((mul_eq_zero.mp h1).resolve_left (by positivity))

theorem gapTest (γ e x y δ ε : ℝ) (spec : x = y ∨ δ ≤ |y-x|)
    (positive : ε < γ*e) (small : γ*e + ε < δ)
    (balance : |(y-x)-γ*e| ≤ ε) : False := by
  obtain ⟨lo,hi⟩ := abs_le.mp balance
  rcases spec with he|hg
  · linarith
  · rw [abs_of_pos (by linarith : 0 < y-x)] at hg
    linarith

theorem separated (x y u v r : ℝ) (h : |u-v| > 2*r)
    (hu : |(y-x)-u| ≤ r) (hv : |(y-x)-v| ≤ r) : False := by
  obtain ⟨h1,h2⟩ := abs_le.mp hu
  obtain ⟨h3,h4⟩ := abs_le.mp hv
  exact (not_le.mpr h) (abs_le.mpr ⟨by linarith, by linarith⟩)

variable {X W : Type*} [Fintype X] [Fintype W]

/-- For any fixed initial sector at most one word per final sector can be allowed. -/
theorem count (ok : W → X → Prop) [DecidablePred (fun w => ∃ y, ok w y)]
    (disjoint : ∀ w v y, ok w y → ok v y → w = v) :
    (univ.filter (fun w => ∃ y, ok w y)).card ≤ Fintype.card X := by
  classical
  let A := univ.filter (fun w => ∃ y, ok w y)
  have cert : ∀ w : A, ∃ y, ok w.val y := fun w => (mem_filter.mp w.property).2
  let pick : A → X := fun w => (cert w).choose
  have inj : Function.Injective pick := by
    intro u v he
    apply Subtype.ext
    have hu : ok u.val (pick u) := (cert u).choose_spec
    have hv : ok v.val (pick v) := (cert v).choose_spec
    rw [he] at hu
    exact disjoint _ _ _ hu hv
  simpa only [Fintype.card_coe, A] using Fintype.card_le_of_injective pick inj

/-- A bound on the sum of success probabilities, allowing unavailable starting sectors. -/
theorem packed (p : W → ℝ) (μ : X → ℝ) (ok : W → X → X → Prop)
    [∀ x, DecidablePred (fun w => ∃ y, ok w x y)]
    (pos : ∀ x, 0 ≤ μ x) (total : ∑ x, μ x = 1)
    (fit : ∀ w, p w ≤ ∑ x, if (∃ y, ok w x y) then μ x else 0)
    (one : ∀ w v x y, ok w x y → ok v x y → w = v) :
    (∑ w, p w) ≤ (Fintype.card X : ℝ) := by
  calc
    _ ≤ ∑ w, ∑ x, if (∃ y, ok w x y) then μ x else 0 := sum_le_sum (fun w _ => fit w)
    _ = ∑ x, ∑ w, if (∃ y, ok w x y) then μ x else 0 := sum_comm
    _ ≤ ∑ x, (Fintype.card X : ℝ) * μ x := by
      refine sum_le_sum (fun x _ => ?_)
      have c := count (fun w y => ok w x y) (fun w v y => one w v x y)
      rw [← sum_filter, sum_const, nsmul_eq_mul]
      exact mul_le_mul_of_nonneg_right (Nat.cast_le.mpr c) (pos x)
    _ = _ := by rw [← mul_sum, total, mul_one]

theorem scaleExample : (3/4:ℝ)*(9/4)*(7/3-1)/(3/4+9/4) = 3/4 := by norm_num

/-- There is no diagonal transition for a strictly positive request. -/
theorem strictCount (x : X) (ok : W → X → Prop)
    [DecidablePred (fun w => ∃ y, ok w y)]
    (diagonal : ∀ w, ¬ ok w x)
    (disjoint : ∀ w v y, ok w y → ok v y → w = v) :
    (univ.filter (fun w => ∃ y, ok w y)).card + 1 ≤ Fintype.card X := by
  classical
  let A := univ.filter (fun w => ∃ y, ok w y)
  have cert : ∀ w : A, ∃ y, ok w.val y := fun w => (mem_filter.mp w.property).2
  let pick : Option A → X := fun w => w.elim x (fun z => (cert z).choose)
  have inj : Function.Injective pick := by
    intro u v he
    cases u with
    | none =>
      cases v with
      | none => rfl
      | some v =>
        have h : ok v.val (pick (some v)) := (cert v).choose_spec
        rw [← he] at h
        exact (diagonal _ h).elim
    | some u =>
      have h : ok u.val (pick (some u)) := (cert u).choose_spec
      rw [he] at h
      cases v with
      | none => exact (diagonal _ h).elim
      | some v =>
        have hv : ok v.val (pick (some v)) := (cert v).choose_spec
        exact congrArg some (Subtype.ext (disjoint _ _ _ h hv))
  simpa only [Fintype.card_option, Fintype.card_coe, A] using
    Fintype.card_le_of_injective pick inj

end Recoil
#print axioms Recoil.add
#print axioms Recoil.calibrate
#print axioms Recoil.middle
#print axioms Recoil.cost
#print axioms Recoil.equalGain
#print axioms Recoil.gapTest
#print axioms Recoil.separated
#print axioms Recoil.count
#print axioms Recoil.packed
#print axioms Recoil.scaleExample
#print axioms Recoil.strictCount
