import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace Tree441
open Finset
open scoped Classical
noncomputable section

variable {α : Type*} (s : Finset (List α))

def below (u x : List α) : Prop := ∃ t, x = u ++ t

def antichain : Prop := ∀ u ∈ s, ∀ x ∈ s, below u x → x = u

-- A halt on first entry into any predicate gives a prefix-free set of words.
theorem first (event : List α → Prop)
    (hit : ∀ x ∈ s, event x)
    (early : ∀ x ∈ s, ∀ u t, x = u ++ t → t ≠ [] → ¬ event u) :
    antichain s := by
  intro u hu x hx he
  obtain ⟨t, ht⟩ := he
  by_cases h : t = []
  · simpa only [h, List.append_nil] using ht
  · exact (early x hx u t ht h (hit u hu)).elim

theorem sameDepth (N : ℕ) (len : ∀ x ∈ s, x.length = N) : antichain s := by
  intro u hu x hx he
  obtain ⟨t, rfl⟩ := he
  have h := len _ hx
  rw [List.length_append, len u hu] at h
  have ht : t = [] := List.length_eq_zero_iff.mp (by omega)
  rw [ht, List.append_nil]

variable (w : List α → ℝ)

def mass (u : List α) : ℝ := ∑ x ∈ s, if below u x then w x else 0

theorem atRoot : mass s w [] = ∑ x ∈ s, w x := by
  apply sum_congr rfl
  intro x _
  exact ite_eq_left (show below [] x from ⟨x, by simp⟩)

theorem atHit (h : antichain s) (u : List α) (hu : u ∈ s) :
    mass s w u = w u := by
  unfold mass
  rw [sum_eq_single_of_mem u hu]
  · exact ite_eq_left (show below u u from ⟨[], by simp⟩)
  · exact fun x hx hne => ite_eq_right (fun he => hne (h u hu x hx he))

theorem atEnd (u : List α) (hu : u ∉ s)
    (len : ∀ x ∈ s, x.length ≤ u.length) : mass s w u = 0 := by
  apply sum_eq_zero
  intro x hx
  apply ite_eq_right
  rintro ⟨t, rfl⟩
  have hk := len _ hx
  rw [List.length_append] at hk
  have ht : t = [] := List.length_eq_zero_iff.mp (by omega)
  exact hu (by simpa only [ht, List.append_nil] using hx)

variable [Fintype α]

-- Every strictly later hit is charged to a child, once in the needed direction.
theorem branch (hw : ∀ x, 0 ≤ w x) (u : List α) (hu : u ∉ s) :
    mass s w u ≤ ∑ i : α, mass s w (u ++ [i]) := by
  unfold mass
  rw [sum_comm (s := univ)]
  apply sum_le_sum
  intro x hx
  have pos (i : α) (_ : i ∈ univ) :
      0 ≤ if below (u ++ [i]) x then w x else 0 := by
    split
    · exact hw x
    · exact le_rfl
  by_cases h : below u x
  · rw [ite_eq_left h]
    obtain ⟨t, ht⟩ := h
    cases t with
    | nil =>
      rw [List.append_nil] at ht
      exact (hu (ht ▸ hx)).elim
    | cons i t =>
      have he : below (u ++ [i]) x := ⟨t, by simpa using ht⟩
      exact le_trans (ite_eq_left he).symm.le (single_le_sum pos (mem_univ i))
  · rw [ite_eq_right h]
    exact sum_nonneg pos

-- The one-step multiplier a may exceed one. No descendants beyond N are needed.
theorem tree (N : ℕ) (a : ℝ) (ha : 1 ≤ a) (hw : ∀ x, 0 ≤ w x)
    (flow : ∀ u : List α, u.length < N → (∑ i : α, w (u ++ [i])) ≤ a * w u)
    (h : antichain s) (len : ∀ x ∈ s, x.length ≤ N) :
    (∑ x ∈ s, w x) ≤ a^N * w [] := by
  have bound (k : ℕ) (u : List α) (hu : u.length + k = N) :
      mass s w u ≤ a^k * w u := by
    induction k generalizing u with
    | zero =>
      rw [pow_zero, one_mul]
      by_cases stop : u ∈ s
      · exact (atHit s w h u stop).le
      · rw [atEnd s w u stop (fun x hx => (len x hx).trans (by omega))]
        exact hw u
    | succ k ih =>
      by_cases stop : u ∈ s
      · rw [atHit s w h u stop]
        exact le_mul_of_one_le_left (hw u) (one_le_pow₀ ha)
      have step (i : α) : mass s w (u ++ [i]) ≤ a^k * w (u ++ [i]) := by
        apply ih
        rw [List.length_append, List.length_singleton]
        omega
      refine le_trans (branch s w hw u stop) ?_
      refine le_trans (sum_le_sum fun i _ => step i) ?_
      rw [← mul_sum, pow_succ, mul_assoc]
      exact mul_le_mul_of_nonneg_left (flow u (by omega)) (pow_nonneg (zero_le_one.trans ha) _)
  rw [← atRoot s w]
  exact bound N [] (by simp)

theorem normalized (N : ℕ) (hw : ∀ x, 0 ≤ w x) (root : w [] ≤ 1)
    (flow : ∀ u : List α, u.length < N → (∑ i : α, w (u ++ [i])) ≤ w u)
    (h : antichain s) (len : ∀ x ∈ s, x.length ≤ N) :
    (∑ x ∈ s, w x) ≤ 1 := by
  have t := tree s w N 1 le_rfl hw (fun u hu => by simpa using flow u hu) h len
  rw [one_pow, one_mul] at t
  exact t.trans root

theorem crossing (p : List α → ℝ) (N : ℕ) (a L : ℝ) (ha : 1 ≤ a) (hL : 0 < L)
    (hw : ∀ x, 0 ≤ w x) (root : w [] ≤ 1)
    (flow : ∀ u : List α, u.length < N → (∑ i : α, w (u ++ [i])) ≤ a * w u)
    (h : antichain s) (len : ∀ x ∈ s, x.length ≤ N)
    (penalty : ∀ x ∈ s, L * p x ≤ w x) :
    (∑ x ∈ s, p x) ≤ a^N / L := by
  apply (le_div_iff₀ hL).mpr
  rw [mul_comm, mul_sum]
  exact (sum_le_sum penalty).trans ((tree s w N a ha hw flow h len).trans
    (mul_le_of_le_one_right (pow_nonneg (zero_le_one.trans ha) _) root))

def cost (q : α → ℝ) (x : List α) : ℝ := (x.map q).prod

omit [Fintype α] in
theorem costPos (q : α → ℝ) (hq : ∀ i, 0 ≤ q i) (x : List α) : 0 ≤ cost q x := by
  induction x with
  | nil => simp [cost]
  | cons i x ih => exact mul_nonneg (hq i) ih

-- The child probabilities may depend on the entire preceding word.
theorem weighted (p : List α → ℝ) (q : α → ℝ) (N : ℕ) (a L : ℝ)
    (ha : 1 ≤ a) (hL : 0 < L) (hp : ∀ x, 0 ≤ p x) (hq : ∀ i, 0 ≤ q i)
    (root : p [] ≤ 1)
    (localBound : ∀ u : List α, u.length < N →
      (∑ i : α, p (u ++ [i]) * q i) ≤ a * p u)
    (h : antichain s) (len : ∀ x ∈ s, x.length ≤ N)
    (penalty : ∀ x ∈ s, L ≤ cost q x) :
    (∑ x ∈ s, p x) ≤ a^N / L := by
  apply crossing s (fun x => p x * cost q x) p N a L ha hL
    (fun x => mul_nonneg (hp x) (costPos q hq x)) (by simpa [cost] using root) _ h len
  · intro x hx
    rw [mul_comm L]
    exact mul_le_mul_of_nonneg_left (penalty x hx) (hp x)
  · intro u hu
    have app (i : α) : cost q (u ++ [i]) = q i * cost q u := by simp [cost, mul_comm]
    simp_rw [app, ← mul_assoc]
    rw [← sum_mul]
    exact mul_le_mul_of_nonneg_right (localBound u hu) (costPos q hq u)

-- Product weights give the finite Kraft bound even for a nonuniform alphabet.
theorem kraft (q : α → ℝ) (hq : ∀ i, 0 ≤ q i) (total : ∑ i, q i ≤ 1)
    (N : ℕ) (h : antichain s) (len : ∀ x ∈ s, x.length ≤ N) :
    (∑ x ∈ s, cost q x) ≤ 1 := by
  apply normalized s (cost q) N (costPos q hq) (by simp [cost]) _ h len
  intro u _
  have app (i : α) : cost q (u ++ [i]) = cost q u * q i := by simp [cost]
  simp_rw [app]
  rw [← mul_sum]
  exact mul_le_of_le_one_right (costPos q hq u) total

theorem cardBound (q : α → ℝ) (hq : ∀ i, 0 ≤ q i) (total : ∑ i, q i ≤ 1)
    (N : ℕ) (h : antichain s) (len : ∀ x ∈ s, x.length ≤ N)
    (t : ℝ) (ht : 0 < t) (keep : ∀ x ∈ s, t ≤ cost q x) :
    (s.card : ℝ) ≤ 1 / t := by
  apply (le_div_iff₀ ht).mpr
  have v := (sum_le_sum keep).trans (kraft s q hq total N h len)
  rwa [sum_const, nsmul_eq_mul] at v

end
end Tree441

#print axioms Tree441.first
#print axioms Tree441.sameDepth
#print axioms Tree441.atRoot
#print axioms Tree441.atHit
#print axioms Tree441.atEnd
#print axioms Tree441.branch
#print axioms Tree441.tree
#print axioms Tree441.normalized
#print axioms Tree441.crossing
#print axioms Tree441.costPos
#print axioms Tree441.weighted
#print axioms Tree441.kraft
#print axioms Tree441.cardBound
