import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/- Finite parts of the reversible record and reserve argument.
   Rates are in nats. q is a positive normalized tilt. -/

namespace Selection

open Finset Real

theorem pack_inverse (r u K B : ℕ) (hu : u < B) :
    let n := r*B+u
    let m := K*(n/K)+n%K
    (m/B,m%B) = (r,u) := by
  dsimp
  rw [Nat.div_add_mod, Nat.add_comm (r * B), Nat.add_mul_div_right _ _ (by omega : 0 < B),
    Nat.div_eq_of_lt hu, zero_add, Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt hu]

theorem pack_fits (r u K B : ℕ) (hr : r < K) (hu : u < B) :
    (r*B+u)/K < B ∧ (r*B+u)%K < K := by
  have hk : 0 < K := by omega
  refine ⟨(Nat.div_lt_iff_lt_mul hk).mpr ?_, Nat.mod_lt _ hk⟩
  calc
    r*B+u < r*B+B := Nat.add_lt_add_left hu _
    _ = (r+1)*B := by ring
    _ ≤ K*B := Nat.mul_le_mul_right _ hr
    _ = B*K := Nat.mul_comm _ _

theorem improve_order (a b g h : ℝ) (hab : b ≤ a) (hgh : h ≤ g) :
    a*h+b*g ≤ a*g+b*h := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hab) (sub_nonneg.mpr hgh)]

variable {X : Type*} [Fintype X]

theorem pointwise_cost {p q : ℝ} (hp : 0 < p) (hq : 0 < q) :
    p - q ≤ p * (log p - log q) := by
  have t := log_le_sub_one_of_pos (div_pos hq hp)
  rw [log_div hq.ne' hp.ne'] at t
  have s := mul_le_mul_of_nonneg_left t hp.le
  rw [mul_sub p (q / p), mul_div_cancel₀ _ hp.ne'] at s
  linarith

theorem tilt_cost (p q u : X → ℝ) (hp : ∀ x, 0 < p x) (hq : ∀ x, 0 < q x)
    (hn : ∑ x, p x = ∑ x, q x) :
    ∑ x, p x * (log (q x) - log (u x)) ≤ ∑ x, p x * (log (p x) - log (u x)) := by
  have h : (∑ x, (p x - q x)) + ∑ x, p x * (log (q x) - log (u x)) ≤
      ∑ x, p x * (log (p x) - log (u x)) := by
    rw [← sum_add_distrib]
    exact sum_le_sum fun i _ => by linarith only [pointwise_cost (hp i) (hq i)]
  rwa [sum_sub_distrib, hn, sub_self, zero_add] at h

theorem bias_ceiling (p q u count : X → ℝ) (b t : ℝ)
    (hp : ∀ x, 0 < p x) (hq : ∀ x, 0 < q x)
    (h1 : ∑ x, p x = 1) (h2 : ∑ x, q x = 1)
    (tilt : ∀ x, log (q x) - log (u x) =
      count x * log (2*t) + (b-count x)*log (2*(1-t)))
    (mean : ∑ x, p x * count x = b*t) :
    b * (t * log (2*t) + (1-t) * log (2*(1-t))) ≤
    ∑ x, p x * (log (p x) - log (u x)) := by
  refine le_trans (le_of_eq ?_) (tilt_cost p q u hp hq (h1.trans h2.symm))
  simp_rw [tilt, mul_add, ← mul_assoc, mul_sub (p _) b]
  rw [sum_add_distrib, ← sum_mul, ← sum_mul, sum_sub_distrib, ← sum_mul, mean, h1]
  ring

theorem permutation_cost (p q : X → ℝ) (e : Equiv.Perm X) (h : ∀ x, q (e x) = q x) :
    ∑ x, p (e x) * (log (p (e x)) - log (q x)) =
    ∑ x, p x * (log (p x) - log (q x)) := by
  convert Equiv.sum_comp e (fun x => p x * (log (p x) - log (q x))) using 1
  simp_rw [h]

theorem ratio (p W : ℝ) (hp : p < 1) (hw : 0 < W) :
    p * (1/(1+W)) = p / ((1-p)*W) * ((1-p)*(W/(1+W))) := by
  have h : 0 < 1-p := by linarith
  have a : 0 < 1+W := by linarith
  field_simp

theorem drift (p W : ℝ) (hw : 0 < W) :
    (1-p)*(W/(1+W)) < p*(1/(1+W)) ↔ W/(1+W) < p := by
  have h : 0 < 1+W := by linarith
  rw [← mul_div_assoc, ← mul_div_assoc, div_lt_div_iff_of_pos_right h, div_lt_iff₀ h]
  constructor <;> intro a <;> linarith

theorem ladder_balance (j : ℕ) (r u v : ℝ) (h : u = r*v) :
    r^j * (u/2) = r^(j+1) * (v/2) := by
  rw [h, pow_succ]
  ring

theorem stationarity (a : X → ℝ) (P : X → X → ℝ)
    (row : ∀ i, ∑ j, P i j = 1)
    (db : ∀ i j, a i * P i j = a j * P j i) (j : X) :
    ∑ i, a i * P i j = a j := by
  simp_rw [fun i => db i j]
  rw [← mul_sum, row, mul_one]

theorem level_bounds (u v a b lo hi : ℝ) (hv : 0 < v)
    (h : a*u = b*v) (ha : 0 ≤ a) (l : lo*v ≤ u) (r : u ≤ hi*v) :
    a*lo ≤ b ∧ b ≤ a*hi := by
  constructor
  · apply le_of_mul_le_mul_right _ hv
    rw [← h, mul_assoc]
    exact mul_le_mul_of_nonneg_left l ha
  · apply le_of_mul_le_mul_right _ hv
    rw [← h, mul_assoc]
    exact mul_le_mul_of_nonneg_left r ha

end Selection

#print axioms Selection.pack_inverse
#print axioms Selection.pack_fits
#print axioms Selection.improve_order
#print axioms Selection.pointwise_cost
#print axioms Selection.tilt_cost
#print axioms Selection.bias_ceiling
#print axioms Selection.permutation_cost
#print axioms Selection.ratio
#print axioms Selection.drift
#print axioms Selection.ladder_balance
#print axioms Selection.stationarity
#print axioms Selection.level_bounds
