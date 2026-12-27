import Mathlib.Tactic.Module
import Mathlib.Basic.Complex.Basic
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Tactic.Abel
import Mathlib.Tactic.GCongr
import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.GroupWithZero.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

open Finset
open scoped RealInnerProductSpace
namespace Record304
noncomputable section
set_option maxHeartbeats 1200000

section Transfer
variable {E R : Type} [AddCommGroup E] [Module ℂ E] [AddCommGroup R] [Module ℂ R]

/-- A reflection in the range of an isometry, given a left inverse. -/
def turn (D : E →ₗ[ℂ] R) (A : R →ₗ[ℂ] E) (v : R) := D (A v) + D (A v) - v

theorem turn_twice (D : E →ₗ[ℂ] R) (A : R →ₗ[ℂ] E)
    (h : ∀ x, A (D x) = x) (v : R) : turn D A (turn D A v) = v := by
  simp only [turn, map_add, map_sub, h]
  abel

theorem exact_transfer (D J : E →ₗ[ℂ] R) (A B : R →ₗ[ℂ] E)
    (h : ∀ x, A (D x) = x)
    (hj : ∀ x, A (J x) + A (J x) = x)
    (hd : ∀ x, B (D x) + B (D x) = x) (x : E) :
    turn D A (-turn J B (D x)) = J x := by
  have he : -turn J B (D x) = D x - J x := by
    unfold turn
    rw [← map_add, hd]
    abel
  rw [he]
  unfold turn
  rw [← map_add, map_sub, h]
  have hs : x - A (J x) + (x - A (J x)) = x := by
    calc
      _ = x + x - (A (J x) + A (J x)) := by abel
      _ = x := by rw [hj]; abel
  rw [hs]
  abel

theorem error_after_reflections (D : E →ₗ[ℂ] R) (A : R →ₗ[ℂ] E)
    (h : ∀ x, A (D x) = x) (x : E) (y : R) :
    turn D A (D x - y) - y = D (x - (A y + A y)) := by
  simp only [turn, map_add, map_sub, h]
  abel

theorem calibration_overlap (f : E →ₗ[ℂ] R) (adj : R →ₗ[ℂ] E)
    (c : E →ₗ[ℂ] R) (a b : E →ₗ[ℂ] E)
    (hc : ∀ x, adj (c x) = 0)
    (ha : ∀ x, adj (f (a x)) + adj (f (a x)) = x) (x : E) :
    adj (f (a x) + c (b x)) + adj (f (a x) + c (b x)) = x := by
  simp only [map_add, hc, add_zero, ha]

theorem bad_component (B : E →ₗ[ℂ] R) (D : R →ₗ[ℂ] E) (Y : R →ₗ[ℂ] R)
    (x : E) (v : R) (z : ℂ)
    (h : Y (B x) + (z-1) • B (D v) = 0) :
    Y (B x) = B ((1-z) • D v) := by
  rw [map_smul, show 1-z = -(z-1) by ring, neg_smul]
  exact eq_neg_of_add_eq_zero_left h

theorem preserve_kernel (B : E →ₗ[ℂ] R) (T : E →ₗ[ℂ] E) (Y : R →ₗ[ℂ] R)
    (h : ∀ x, Y (B x) = B (T x)) (x : E) (hx : B x = 0) : B (T x) = 0 := by
  rw [← h, hx, map_zero]

theorem one_click_forces_phase (B : E →ₗ[ℂ] R) (T : E →ₗ[ℂ] E)
    (Y : R →ₗ[ℂ] R) (y : ℂ) (x : E) (V : Submodule ℂ E)
    (inj : Set.InjOn B V) (hx : x ∈ V) (ht : T x ∈ V)
    (hy : Y (B x) = y • B x) (h : Y (B x) = B (T x)) :
    T x = y • x := by
  apply inj ht (V.smul_mem y hx)
  rw [map_smul, ← h, hy]
end Transfer

theorem unit_phase_real_part (a b u v : ℝ)
    (phase : a*a + b*b = 1) (ne : a ≠ 1)
    (hre : (1-a)*u + b*v = 1) (him : (1-a)*v - b*u = 0) :
    u = 1/2 := by
  have h : (1-a) * (2*u-1) = 0 := by
    linear_combination (1-a)*hre - b*him - u*phase
  have h1 := (mul_eq_zero.mp h).resolve_left (sub_ne_zero.mpr (Ne.symm ne))
  linarith

theorem quarter_required {g d : ℝ} (h : d = g - 1/2) (bound : |d| ≤ g) :
    1/4 ≤ g := by
  linarith [(abs_le.mp bound).1]

theorem fifteen_fails {g : ℝ} (h : g < 229618/1000000) :
    ¬ |g-1/2| ≤ g := by
  intro b
  linarith [quarter_required (d := g-1/2) rfl b]

theorem sixteen_works {a b : ℝ} (ha : 322219/1000000 < a)
    (hb : 265993/1000000 < b) :
    1/4 < min a b := by
  exact lt_min (by linarith) (by linarith)

theorem tilt_possible {g : ℝ} (hg : 1/4 ≤ g) :
    0 ≤ 1 - (1 / (4*g)) := by
  have hp : 0 < 4*g := by linarith
  exact sub_nonneg.mpr ((div_le_iff₀ hp).mpr (by linarith))

theorem packet_dimensions :
    Nat.choose 8 4 = 70 ∧ Nat.choose 16 4 = 1820 ∧ Nat.choose 24 4 = 10626 := by
  decide +kernel

theorem amplified_success (p : ℝ) :
    1 - p*(3-4*p)^2 = (1-p)*(1-4*p)^2 := by ring

theorem quarter_perfect {p : ℝ} (h : p < 1) :
    p*(3-4*p)^2 = 1 ↔ p = 1/4 := by
  constructor
  · intro e
    have hx := amplified_success p
    rw [e, sub_self] at hx
    have hy := (mul_eq_zero.mp hx.symm).resolve_left (by linarith)
    nlinarith
  · rintro rfl
    norm_num

theorem stable_reflection {p d : ℝ} (hp : 0 ≤ p)
    (hd : |p - 1/4| ≤ d) : 1 - p*(3-4*p)^2 ≤ 16*d^2 := by
  rw [amplified_success]
  have h2 : (1-4*p)^2 ≤ (4*d)^2 := by
    have h1 := abs_le.mp hd
    nlinarith [h1.1, h1.2]
  nlinarith [mul_nonneg hp (sq_nonneg (1-4*p))]

theorem robust_recalibration {s δ : ℝ} (hs : 265993/1000000 < s^2)
    (hp : 0 ≤ s) (hδ : δ ≤ 15/1000) : 1/2 < s - δ := by
  have he : 515/1000 < s := by nlinarith
  linarith

theorem projected_inverse {u v x : ℝ} (hu : u ≤ 4000*v)
    (h : x ≤ u + x/2) : x/8000 ≤ v := by linarith

theorem one_step_error {m d : ℚ} (hm : m ≤ 96000/(2^50))
    (hd : 0 ≤ d) (hd' : d ≤ 101/(2^50)) :
    (1+d)^2*m + 2*d+d^2+(2+d)*100/(2^50) ≤ m+500/(2^50) := by
  have hm' := mul_le_mul_of_nonneg_left hm (show 0 ≤ 2*d+d^2 by positivity)
  have he : d^2 ≤ (101/(2^50))^2 := by gcongr
  linarith

def setting (N j : ℕ) : ℕ :=
  if j = N then 0 else if j < 48 then j else if j ≤ 50 then j-47 else j-3

def allowed (j b : ℕ) : Prop := b ≤ 4 ∧ b ≤ j ∧ (j ≤ b+46 ∨ b = 4)

theorem setting_in_range {N j : ℕ} (hn : 51 ≤ N) (hj : j ≤ N) :
    setting N j < N - 3 := by
  unfold setting
  split_ifs <;> omega

theorem unambiguous_hand {N j k b : ℕ} (hn : 51 ≤ N) (hj : j ≤ N) (hk : k ≤ N)
    (hj' : allowed j b) (hk' : allowed k b) (he : setting N j = setting N k) :
    j = k := by
  unfold setting at he
  unfold allowed at hj' hk'
  split_ifs at he <;> omega

theorem shared_four {j : ℕ} (hj : 4 ≤ j) : allowed j 4 :=
  ⟨le_rfl, hj, Or.inr rfl⟩

theorem clock_returns {N : ℕ} (hn : 51 ≤ N) : setting N 0 = setting N N := by
  unfold setting
  split_ifs <;> omega

theorem counts : 10626 * 48 = 510048 ∧ 70 * 52 = 3640 ∧
    1 + 1226 + 1470 + 490 + 70 = 3257 ∧ 70 * (96 - 47) = 3430 := by decide

theorem cycle_slack :
    (24:ℚ)*112/1000*(12/100)/(1-12/100) < (1-35/100)/(1+35/100) := by norm_num

theorem cubic_lower (x : ℝ) (hx : x ≤ 10) :
    0.005 ≤ 0.062 - 0.0087*x + 0.00039*x^2 - 0.000009*x^3 := by
  have he : 0 ≤ 0.0036*(10-x)+0.00012*(10-x)^2+0.000009*(10-x)^3 := by
    have h : 0 ≤ 10-x := by linarith
    positivity
  linarith

theorem imperfect_three_stage :
    ((314159266:ℚ)/100000000 * (217234/1000000) + (50/100 + 2173/10000 + 1514/10000)/1000)^2 < 467/1000 := by norm_num

section Calibration
variable {E R : Type} [AddCommGroup E] [Module ℂ E] [AddCommGroup R] [Module ℂ R]

theorem two_reflections (D J : E →ₗ[ℂ] R) (A B : R →ₗ[ℂ] E)
    (h : ∀ x, A (D x) = x) (x : E) :
    turn D A (-turn J B (D x)) =
    D (x - (4:ℂ) • A (J (B (D x)))) + J ((2:ℂ) • B (D x)) := by
  simp only [turn, map_add, map_sub, map_neg, map_smul, h]
  module

theorem hidden_relabeling (D J : E →ₗ[ℂ] R) (A B : R →ₗ[ℂ] E)
    (h : ∀ x, A (D x) = x)
    (hj : ∀ x, A (J x) + A (J x) = x)
    (hd : ∀ x, B (D x) + B (D x) = x) (W : E →ₗ[ℂ] E) (x : E) :
    turn D A (-turn J B (D (W x))) = J (W x) :=
  exact_transfer D J A B h hj hd (W x)

theorem projected_record (D J : E →ₗ[ℂ] R) (A B : R →ₗ[ℂ] E)
    (h : ∀ x, A (D x) = x) (hj : ∀ x, B (J x) = x) (x : E) :
    B (turn D A (-turn J B (D x))) =
      (3:ℂ) • B (D x) - (4:ℂ) • B (D (A (J (B (D x))))) := by
  rw [two_reflections D J A B h]
  simp only [map_add, map_sub, map_smul, hj]
  module

end Calibration

end

#print axioms turn_twice
#print axioms exact_transfer
#print axioms error_after_reflections
#print axioms calibration_overlap
#print axioms bad_component
#print axioms preserve_kernel
#print axioms one_click_forces_phase
#print axioms unit_phase_real_part
#print axioms quarter_required
#print axioms fifteen_fails
#print axioms sixteen_works
#print axioms tilt_possible
#print axioms packet_dimensions
#print axioms amplified_success
#print axioms quarter_perfect
#print axioms stable_reflection
#print axioms robust_recalibration
#print axioms projected_inverse
#print axioms one_step_error
#print axioms setting_in_range
#print axioms unambiguous_hand
#print axioms shared_four
#print axioms clock_returns
#print axioms counts
#print axioms cycle_slack
#print axioms cubic_lower
#print axioms imperfect_three_stage
#print axioms two_reflections
#print axioms hidden_relabeling
#print axioms projected_record
end Record304
