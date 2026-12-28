import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Seam325
open Finset
noncomputable section

variable {ι κ : Type}

theorem step_back (s : Finset ι) (x a : ι → ℝ)
    (hx : ∀ i ∈ s, x i ≠ 0)
    (h : ∀ j : ℕ, j < s.card → ∑ i ∈ s, a i * x i ^ (1+j) = 0) :
    ∑ i ∈ s, a i = 0 := by
  classical
  induction s using Finset.induction_on generalizing a with
  | empty => simp
  | @insert i s hi ih =>
    have hi' := hx i (mem_insert_self i s)
    have hs : ∀ k ∈ s, x k ≠ 0 := fun k hk => hx k (mem_insert_of_mem hk)
    simp only [card_insert_of_notMem hi, sum_insert hi] at h
    let b (k : ι) := a k * (x k-x i)
    have hh : ∀ j : ℕ, j < s.card → ∑ k ∈ s, b k * x k ^ (1+j) = 0 := by
      intro j hj
      have hv (k : ι) : b k * x k ^ (1+j) =
          a k * x k ^ (1+(j+1)) - x i * (a k * x k ^ (1+j)) := by
        unfold b
        rw [← Nat.add_assoc, pow_succ]
        ring
      have h₀ := h j (by omega)
      have h₁ := h (j+1) (by omega)
      rw [← Nat.add_assoc, pow_succ] at h₁
      simp only [hv, sum_sub_distrib, ← mul_sum]
      rw [show (∑ k ∈ s, a k * x k ^ (1+(j+1))) = -(a i * (x i ^ (1+j) * x i)) by
        rw [← Nat.add_assoc]
        simp only [pow_succ] at h₁ ⊢
        linarith]
      nlinarith [congrArg (fun z => x i * z) h₀]
    have hb := ih b hs hh
    simp only [b,mul_sub,sum_sub_distrib,← sum_mul] at hb
    have hz := h 0 (by omega)
    simp only [Nat.add_zero, pow_one] at hz
    rw [sum_insert hi]
    apply (mul_eq_zero.mp (show (a i + ∑ k ∈ s, a k) * x i = 0 from by linarith)).resolve_right hi'

theorem vanish (s : Finset ι) (x a : ι → ℝ) (r : ℕ)
    (hx : ∀ i ∈ s, x i ≠ 0)
    (h : ∀ j : ℕ, j < s.card → ∑ i ∈ s, a i * x i ^ (r+j) = 0) :
    ∑ i ∈ s, a i = 0 := by
  induction r with
  | zero =>
    by_cases he : s.card=0
    · rw [card_eq_zero.mp he]
      simp
    · simpa using h 0 (by omega)
  | succ r ih =>
    have low : ∑ i ∈ s, a i*x i^r = 0 := by
      apply step_back s x (fun i => a i*x i^r) hx
      intro j hj
      simp only [mul_assoc, ← pow_add, ← Nat.add_assoc]
      exact h j hj
    apply ih
    rintro (_|j) hj
    · exact low
    · rw [show r+(j+1) = r+1+j by omega]
      exact h j (by omega)

variable [Fintype ι] [Fintype κ]

def power (x : ι → ℝ) (n : ℕ) := ∑ i, (x i)^n

theorem rank_from_powers (x : ι → ℝ) (y : κ → ℝ) (r : ℕ)
    (hx : ∀ i, x i ≠ 0) (hy : ∀ j, y j ≠ 0)
    (h : ∀ n : ℕ, n < Fintype.card ι + Fintype.card κ →
        power x (r+n) = power y (r+n)) :
    Fintype.card ι = Fintype.card κ := by
  let w := Sum.elim x y
  let a : ι ⊕ κ → ℝ := Sum.elim (fun _ => 1) (fun _ => -1)
  have hw : ∀ i ∈ univ, w i ≠ 0 := by
    rintro (i|j) _
    · exact hx i
    · exact hy j
  have hsum : ∀ n : ℕ, n < (univ : Finset (ι ⊕ κ)).card →
      ∑ i, a i * w i ^ (r+n) = 0 := by
    intro n hn
    rw [card_univ,Fintype.card_sum] at hn
    rw [Fintype.sum_sum_type]
    simpa [w,a,power,sub_eq_add_neg] using sub_eq_zero.mpr (h n hn)
  have hz := vanish univ w a r hw hsum
  rw [Fintype.sum_sum_type] at hz
  simp [a] at hz
  rw [← sub_eq_add_neg, sub_eq_zero] at hz
  exact_mod_cast hz

theorem joined (x : ι → ℝ) (y : κ → ℝ) (n : ℕ) :
    power (fun u : ι × κ => (x u.1)^4 * y u.2) n =
    power x (4*n) * power y n := by
  simp only [power,Fintype.sum_prod_type,mul_pow,pow_mul,← mul_sum,← sum_mul]

theorem swap_time (F : ℕ → ℕ → ℕ → ℝ) (p n : ℕ)
    (hp : 3 ≤ p) (hn : 3 ≤ n)
    (turn : ∀ l i j : ℕ, 3 ≤ i → 3 ≤ j → F l i j = F l j i)
    (same : ∀ i j : ℕ, 3 ≤ i → 3 ≤ j → F 1 (4*i) j = F 2 i j) :
    F 1 p (4*n) = F 2 p n := by
  rw [turn 1 p _ hp (by omega), same n p hn hp, turn 2 n p hn hp]

variable {α β : Type} [Fintype α] [Fintype β]

theorem circle_ranks (F : ℕ → ℕ → ℕ → ℝ) (p : ℕ) (hp : 3 ≤ p)
    (a : ι → ℝ) (b : κ → ℝ) (c : α → ℝ) (d : β → ℝ)
    (ha : ∀ i, a i ≠ 0) (hb : ∀ i, b i ≠ 0)
    (hc : ∀ i, c i ≠ 0) (hd : ∀ i, d i ≠ 0)
    (small : ∀ n : ℕ, 3 ≤ n → power a n = F 1 p n * power b n)
    (large : ∀ n : ℕ, 3 ≤ n → power c n = F 2 p n * power d n)
    (turn : ∀ l i j : ℕ, 3 ≤ i → 3 ≤ j → F l i j = F l j i)
    (same : ∀ i j : ℕ, 3 ≤ i → 3 ≤ j → F 1 (4*i) j = F 2 i j) :
    Fintype.card ι * Fintype.card β = Fintype.card κ * Fintype.card α := by
  let x := fun z : ι × β => (a z.1)^4 * d z.2
  let y := fun z : κ × α => (b z.1)^4 * c z.2
  have hx (z : ι × β) : x z ≠ 0 := mul_ne_zero (pow_ne_zero _ (ha z.1)) (hd z.2)
  have hy (z : κ × α) : y z ≠ 0 := mul_ne_zero (pow_ne_zero _ (hb z.1)) (hc z.2)
  have eqs (j : ℕ) : power x (3+j) = power y (3+j) := by
    unfold x y
    rw [joined,joined,small _ (by omega),large _ (by omega),
        swap_time F p (3+j) hp (by omega) turn same]
    ring
  have he := rank_from_powers x y 3 hx hy (fun j _ => eqs j)
  simpa [Fintype.card_prod] using he

end

#print axioms step_back
#print axioms vanish
#print axioms rank_from_powers
#print axioms joined
#print axioms swap_time
#print axioms circle_ranks

end Seam325
