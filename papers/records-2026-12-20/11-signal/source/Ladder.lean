import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/- Echoes on one line. The pulse-spacing factors are kinematic inputs.
   Every chain hypothesis constrains a finite prefix only. No infinite
   sequence of physically prepared laboratories is required. -/
namespace EchoLadder

noncomputable def z (c d v : ℝ) := (d+v)/(c-v)
noncomputable def ratio (c d v w : ℝ) := z c d w / z c d v
noncomputable def factor (N : ℕ) : ℝ := ((N:ℝ)+1)/N

theorem positive {c d v : ℝ} (l : -d < v) (r : v < c) : 0 < z c d v :=
  div_pos (by linarith) (by linarith)

theorem order {c d v w : ℝ} (cd : 0 < c+d) (hv : v < c) (hw : w < c) :
    z c d v < z c d w ↔ v < w := by
  unfold z
  rw [div_lt_div_iff₀ (sub_pos.mpr hv) (sub_pos.mpr hw)]
  constructor
  · intro h
    apply lt_of_mul_lt_mul_left _ cd.le
    linarith
  · intro h
    linarith [mul_lt_mul_of_pos_left h cd]

/-- Cancellation of constant clock-rate factors. -/
theorem echo {c d v w a b : ℝ}
    (hv : v < c) (hw : w < c) (hl : -d < v) (ha : 0 < a) (hb : 0 < b) :
    (b/a*((c-v)/(c-w))) * (a/b*((d+w)/(d+v))) = ratio c d v w := by
  have h₁ := sub_pos.mpr hv
  have h₂ := sub_pos.mpr hw
  have h₃ : 0 < d+v := by linarith
  unfold ratio z
  field_simp

theorem tick_factor {N : ℕ} (hN : 0 < N) : 1 < factor N := by
  unfold factor
  exact (lt_div_iff₀ (by positivity)).mpr (by linarith)

/-- Returning N+1 or more ticks after an interval of N gives a fixed gain. -/
theorem tick_test {N : ℕ} {D : ℝ} (hN : 0 < N)
    (passed : (N:ℝ)+1 ≤ D*N) : factor N ≤ D :=
  (div_le_iff₀ (by positivity)).mpr passed

/-- Product rule for variable measured echo factors on a finite chain. -/
theorem telescope {c d : ℝ} (v : ℕ → ℝ) (n : ℕ)
    (inside : ∀ i ≤ n, -d < v i ∧ v i < c) :
    (∏ i ∈ Finset.range n, ratio c d (v i) (v (i+1))) * z c d (v 0)
       = z c d (v n) := by
  induction n with
  | zero => simp
  | succ n ih =>
    have p := inside n (Nat.le_succ n)
    have h := positive p.1 p.2
    rw [Finset.prod_range_succ, mul_right_comm,
        ih (fun i hi => inside i (Nat.le.step hi))]
    unfold ratio
    exact mul_div_cancel₀ _ h.ne'

theorem ceiling {c d L : ℝ} (v : ℕ → ℝ) (n : ℕ)
    (inside : ∀ i ≤ n, -d < v i ∧ v i < c) (cap : z c d (v n) ≤ L) :
    (∏ i ∈ Finset.range n, ratio c d (v i) (v (i+1))) ≤ L / z c d (v 0) := by
  have h := inside 0 (Nat.zero_le n)
  rw [le_div_iff₀ (positive h.1 h.2), telescope v n inside]
  exact cap

/-- The common multiplier can itself be a block of several handoffs. -/
theorem growth {c d r : ℝ} (v : ℕ → ℝ) (n : ℕ) (hr : 1 < r)
    (inside : ∀ i ≤ n, -d < v i ∧ v i < c)
    (step : ∀ i < n, r ≤ ratio c d (v i) (v (i+1))) :
    r^n * z c d (v 0) ≤ z c d (v n) := by
  induction n with
  | zero => simp
  | succ n ih =>
    have hp := inside n (Nat.le_succ n)
    have next := (le_div_iff₀ (positive hp.1 hp.2)).mp (step n (Nat.lt_succ_self n))
    have prev := ih (fun i hi => inside i (Nat.le.step hi))
        (fun i hi => step i (Nat.lt_succ_of_lt hi))
    rw [pow_succ', mul_assoc]
    exact (mul_le_mul_of_nonneg_left prev (by linarith)).trans next

/-- For every target below c, a finite length suffices. The witnesses
    for different lengths need not extend one another. -/
theorem reach (admitted : ℕ → (ℕ → ℝ) → Prop)
    {c d start target : ℝ} {N : ℕ} (hn : 0 < N)
    (lo : -d < start) (hi : start < c) (ht : target < c)
    (repeatable : ∀ n : ℕ, ∃ v : ℕ → ℝ, admitted n v ∧ v 0 = start ∧
      (∀ i ≤ n, -d < v i ∧ v i < c) ∧
      (∀ i < n, (N:ℝ)+1 ≤ ratio c d (v i) (v (i+1))*N)) :
    ∃ n : ℕ, ∃ v : ℕ → ℝ, admitted n v ∧ v 0 = start ∧
      (∀ i ≤ n, -d < v i ∧ v i < c) ∧
      (∀ i < n, (N:ℝ)+1 ≤ ratio c d (v i) (v (i+1))*N) ∧ target < v n := by
  obtain ⟨n, bound⟩ := pow_unbounded_of_one_lt
      (z c d target / z c d start) (tick_factor hn)
  obtain ⟨v, allowed, hv, dom, step⟩ := repeatable n
  refine ⟨n, v, allowed, hv, dom, step, ?_⟩
  have h := growth v n (tick_factor hn) dom (fun i hi => tick_test hn (step i hi))
  rw [hv] at h
  exact (order (by linarith : 0 < c+d) ht (dom n le_rfl).2).mp
     (((div_lt_iff₀ (positive lo hi)).mp bound).trans_le h)

/-- If a bounds all admitted endpoints and does not exceed c,
    repeatable finite chains force equality of the two fronts. -/
theorem close_front (admitted : ℕ → (ℕ → ℝ) → Prop)
    {c d start a : ℝ} {N : ℕ} (hn : 0 < N)
    (lo : -d < start) (hi : start < c) (le : a ≤ c)
    (bound : ∀ n v, admitted n v → v n ≤ a)
    (repeatable : ∀ n : ℕ, ∃ v : ℕ → ℝ, admitted n v ∧ v 0 = start ∧
      (∀ i ≤ n, -d < v i ∧ v i < c) ∧
      (∀ i < n, (N:ℝ)+1 ≤ ratio c d (v i) (v (i+1))*N)) : a = c := by
  apply le_antisymm le
  by_contra! ht
  obtain ⟨n,v,ok,_,_,_,over⟩ := reach admitted hn lo hi ht repeatable
  exact (not_le.mpr over) (bound n v ok)

theorem cap_example : z 1 1 (4/5) = 9 ∧
    (2:ℝ)^3 * z 1 1 0 ≤ z 1 1 (4/5) ∧ z 1 1 (4/5) < 2^4 * z 1 1 0 := by
  norm_num [z]

theorem fourth_exceeds (v : ℕ → ℝ) (hr : v 0 = 0)
    (inside : ∀ i ≤ 4, -1 < v i ∧ v i < 1)
    (step : ∀ i < 4, 2 ≤ ratio 1 1 (v i) (v (i+1))) : 4/5 < v 4 := by
  have b := growth v 4 (by norm_num : (1:ℝ) < 2) inside step
  rw [hr] at b
  exact (order (by norm_num : (0:ℝ) < 1+1) (by norm_num : (4:ℝ)/5 < 1)
      (inside 4 le_rfl).2).mp (cap_example.2.2.trans_le b)

#print axioms positive
#print axioms order
#print axioms echo
#print axioms tick_factor
#print axioms tick_test
#print axioms telescope
#print axioms ceiling
#print axioms growth
#print axioms reach
#print axioms close_front
#print axioms cap_example
#print axioms fourth_exceeds
end EchoLadder
