import Mathlib.Basic.Real.Basic
import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
R333. Symmetric rank weights and insertion totals.
Ranks start at one. Values of w outside [1,n] are unrestricted.
The insertion formula and the target n-1 are inputs to the comparison.
-/

namespace Median333
noncomputable section

structure Weights (n : ℕ) (w : ℕ → ℝ) : Prop where
  nonneg : ∀ i ∈ Finset.Icc 1 n, 0 ≤ w i
  unitSum : (∑ i ∈ Finset.Icc 1 n, w i) = 1
  mirror : ∀ i ∈ Finset.Icc 1 n, w i = w (n+1-i)

def score (n k : ℕ) (w : ℕ → ℝ) : ℝ :=
  k * w k + ((n:ℝ)-k) * w (k+1)

def cap (n : ℕ) : ℝ := (((n+1)/2 : ℕ) : ℝ)

variable {n : ℕ} {w : ℕ → ℝ}

theorem pair (h : Weights n w) {i j : ℕ}
    (hi : i ∈ Finset.Icc 1 n) (hj : j ∈ Finset.Icc 1 n) (hne : i ≠ j) :
    w i + w j ≤ 1 := by
  have hs : ({i,j} : Finset ℕ) ⊆ Finset.Icc 1 n := by
    intro a ha
    simp only [Finset.mem_insert, Finset.mem_singleton] at ha
    rcases ha with rfl | rfl
    · exact hi
    · exact hj
  have hp := Finset.sum_le_sum_of_subset_of_nonneg (f := w) hs
    (fun x hx _ => h.nonneg x hx)
  simpa [h.unitSum, hne] using hp

theorem half (h : Weights n w) {i : ℕ} (hi : i ∈ Finset.Icc 1 n)
    (hne : i ≠ n+1-i) : w i ≤ 1/2 := by
  have hj : n+1-i ∈ Finset.Icc 1 n := by
    rw [Finset.mem_Icc] at hi ⊢
    omega
  linarith [pair h hi hj hne, h.mirror i hi]

theorem capLower (n : ℕ) : (n:ℝ) ≤ 2*cap n := by
  unfold cap
  exact_mod_cast (show n ≤ 2*((n+1)/2) by omega)

/-- On the lower side, the larger coefficient multiplies a weight of at most
one half except at the unique middle rank of an odd arity. -/
theorem lowerSide (h : Weights n w) (hn : 2 ≤ n) {k : ℕ}
    (hk : 2*k ≤ n) : score n k w ≤ cap n := by
  have hj : k+1 ∈ Finset.Icc 1 n := Finset.mem_Icc.mpr (by omega)
  have hw : (k:ℝ) * (w k + w (k+1)) ≤ k := by
    by_cases he : k = 0
    · simp [he]
    have hi : k ∈ Finset.Icc 1 n := Finset.mem_Icc.mpr (by omega)
    exact mul_le_of_le_one_right (Nat.cast_nonneg _) (pair h hi hj (by omega))
  unfold score
  by_cases he : n = 2*k+1
  · have hc : cap n = (k:ℝ)+1 := by
      unfold cap
      exact_mod_cast (show (n+1)/2 = k+1 by omega)
    have hi : k ∈ Finset.Icc 1 n := Finset.mem_Icc.mpr (by omega)
    have hw' := pair h hi hj (by omega)
    have hn' : (n:ℝ) = 2*k+1 := by exact_mod_cast he
    rw [hc, hn']
    linarith [h.nonneg k hi]
  · have hh := half h hj (by omega)
    have hnk : 0 ≤ (n:ℝ)-2*k := sub_nonneg.mpr (by exact_mod_cast hk)
    linarith [mul_le_mul_of_nonneg_left hh hnk, capLower n]

theorem reflect (h : Weights n w) (hn : 2 ≤ n) {k : ℕ}
    (hk : k ≤ n) (hu : n ≤ 2*k) : score n k w = score n (n-k) w := by
  have hi : k ∈ Finset.Icc 1 n := Finset.mem_Icc.mpr (by omega)
  have h1 := h.mirror k hi
  rw [show n+1-k = n-k+1 by omega] at h1
  unfold score
  rw [Nat.cast_sub hk, h1]
  by_cases he : k = n
  · rw [he]
    ring
  · have h2 := h.mirror (k+1) (Finset.mem_Icc.mpr (by omega))
    rw [show n+1-(k+1) = n-k by omega] at h2
    rw [h2]
    ring

theorem arity (h : Weights n w) (hn : 2 ≤ n) {k : ℕ} (hk : k ≤ n) :
    score n k w ≤ cap n := by
  rcases le_total (2*k) n with hlo | hhi
  · exact lowerSide h hn hlo
  · rw [reflect h hn hk hhi]
    exact lowerSide h hn (by omega)

theorem capStrict (hn : 4 ≤ n) : cap n < (n:ℝ)-1 := by
  rw [lt_sub_iff_add_lt]
  unfold cap
  exact_mod_cast (show (n+1)/2 + 1 < n by omega)

theorem expectation {ι : Type*} (s : Finset ι) (p : ι → ℝ) (k : ι → ℕ)
    (hp : ∀ i ∈ s, 0 ≤ p i) (ht : (∑ i ∈ s, p i) = 1)
    (hk : ∀ i ∈ s, k i ≤ n) (h : Weights n w) (hn : 4 ≤ n) :
    (∑ i ∈ s, p i * score n (k i) w) < (n:ℝ)-1 := by
  calc
    _ ≤ ∑ i ∈ s, p i * cap n := Finset.sum_le_sum fun i hi =>
      mul_le_mul_of_nonneg_left (arity h (by omega) (hk i hi)) (hp i hi)
    _ = cap n := by rw [← Finset.sum_mul, ht, one_mul]
    _ < _ := capStrict hn

theorem ternary (h : Weights 3 w) :
    0 ≤ w 1 ∧ w 1 ≤ 1/2 ∧ w 2 = 1-2*w 1 ∧ w 3 = w 1 := by
  have he : Finset.Icc 1 3 = ({1,2,3} : Finset ℕ) := by decide
  have ht := h.unitSum
  rw [he] at ht
  norm_num at ht
  have h3 : w 3 = w 1 := h.mirror 3 (by decide)
  exact ⟨h.nonneg 1 (by decide), half h (by decide) (by decide), by linarith, h3⟩

theorem scores (h : Weights 3 w) :
    score 3 0 w = 3*w 1 ∧ score 3 1 w = 2-3*w 1 ∧
    score 3 2 w = 2-3*w 1 ∧ score 3 3 w = 3*w 1 := by
  obtain ⟨_, _, h2, h3⟩ := ternary h
  norm_num [score, h2, h3]
  constructor <;> ring

def mean3 (u p : ℝ) : ℝ := (1-p)*(2-3*u) + p*(3*u)

theorem exteriorBound {u p : ℝ} (hu : 0 ≤ u) (hu' : u ≤ 1/2)
    (hp : 0 ≤ p) (hp' : p ≤ 1) :
    p/2 ≤ 2 - mean3 u p := by
  unfold mean3
  linarith [mul_nonneg (sub_nonneg.mpr hp') hu,
    mul_le_mul_of_nonneg_left hu' hp]

theorem exactMedian {u p : ℝ} (hu : 0 ≤ u) (hu' : u ≤ 1/2)
    (hp : 0 ≤ p) (hp' : p ≤ 1) :
    mean3 u p = 2 ↔ u = 0 ∧ p = 0 := by
  constructor
  · intro he
    have hp0 : p = 0 := by linarith [exteriorBound hu hu' hp hp']
    rw [hp0] at he
    unfold mean3 at he
    exact ⟨by linarith, hp0⟩
  · rintro ⟨rfl, rfl⟩
    norm_num [mean3]

/-- Number the old points from zero in sorted order. Removing one of the
k lower points leaves the inserted point at rank k, otherwise at k+1. -/
theorem replacements {k : ℕ} (hk : k ≤ n) (w : ℕ → ℝ) :
    (∑ i ∈ Finset.range n, if i < k then w k else w (k+1)) = score n k w := by
  have hr : Finset.range n = Finset.range (k + (n-k)) := by rw [Nat.add_sub_of_le hk]
  rw [hr, Finset.sum_range_add]
  have hl : (∑ i ∈ Finset.range k, if i < k then w k else w (k+1)) =
      ∑ _i ∈ Finset.range k, w k := by
    apply Finset.sum_congr rfl
    intro i hi
    simp [Finset.mem_range.mp hi]
  rw [hl]
  simp [score, Nat.cast_sub hk]

/-- Grouping the four possible ranks with their actual probabilities. -/
theorem ternaryExpectation (h : Weights 3 w) (a b c d : ℝ)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) (hd : 0 ≤ d)
    (ht : a+b+c+d = 1) :
    a*score 3 0 w + b*score 3 1 w + c*score 3 2 w + d*score 3 3 w = 2 ↔
      w 1 = 0 ∧ w 2 = 1 ∧ w 3 = 0 ∧ a = 0 ∧ d = 0 := by
  obtain ⟨hu, hu', h2, h3⟩ := ternary h
  obtain ⟨e0,e1,e2,e3⟩ := scores h
  have hm : a*score 3 0 w + b*score 3 1 w + c*score 3 2 w + d*score 3 3 w =
      mean3 (w 1) (a+d) := by
    rw [e0,e1,e2,e3, show b = 1-a-c-d by linarith]
    unfold mean3
    ring
  rw [hm, exactMedian hu hu' (add_nonneg ha hd) (by linarith)]
  constructor
  · rintro ⟨hz,he⟩
    exact ⟨hz, by linarith, by linarith, by linarith, by linarith⟩
  · rintro ⟨hz,_,_,ha0,hd0⟩
    exact ⟨hz, by linarith⟩

#print axioms pair
#print axioms half
#print axioms capLower
#print axioms lowerSide
#print axioms reflect
#print axioms arity
#print axioms capStrict
#print axioms expectation
#print axioms ternary
#print axioms scores
#print axioms exteriorBound
#print axioms exactMedian
#print axioms replacements
#print axioms ternaryExpectation

end
end Median333
