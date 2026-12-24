import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Convert
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.IntervalCases

namespace Vote
open Finset
noncomputable section

def A (x : ℝ) := (x-9)*((x-12)*(x-13))*((x-14)*(x-15))
def B (x : ℝ) := (x-9)*((x-12)*(x-13))*((x-15)*(x-16))
def lost (n : ℕ) : ℝ := if n ≤ 8 then 1 else 0

theorem pair (n k : ℕ) : 0 ≤ ((n:ℝ)-k)*((n:ℝ)-k-1) := by
  rcases Nat.lt_or_ge k n with h|h
  · have a : (k:ℝ)+1 ≤ n := by exact_mod_cast Nat.succ_le_of_lt h
    exact mul_nonneg (by linarith) (by linarith)
  · have a : (n:ℝ) ≤ k := by exact_mod_cast h
    exact mul_nonneg_of_nonpos_of_nonpos (by linarith) (by linarith)

theorem barriers (n : ℕ) :
    -294840 * lost n ≤ A n ∧ -336960 * lost n ≤ B n := by
  by_cases h : n ≤ 8
  · interval_cases n <;> norm_num [A,B,lost]
  have u : (9:ℝ) ≤ n := by exact_mod_cast (show 9 ≤ n from Nat.lt_of_not_ge h)
  have p : (0:ℝ) ≤ ((n:ℝ)-12)*((n:ℝ)-13) := by convert pair n 12 using 1; push_cast; ring
  have q : (0:ℝ) ≤ ((n:ℝ)-14)*((n:ℝ)-15) := by convert pair n 14 using 1; push_cast; ring
  have r : (0:ℝ) ≤ ((n:ℝ)-15)*((n:ℝ)-16) := by convert pair n 15 using 1; push_cast; ring
  simp only [A,B,lost,ite_eq_right h,mul_zero]
  exact ⟨mul_nonneg (mul_nonneg (sub_nonneg.mpr u) p) q,
         mul_nonneg (mul_nonneg (sub_nonneg.mpr u) p) r⟩

variable {ι : Type*}
def E (s : Finset ι) (p : ι → ℝ) (g : ι → ℝ) := ∑ j ∈ s, p j*g j

def audits (s : Finset ι) (p : ι → ℝ) (h : ι → ℕ) (d : ℝ) : Prop :=
  (∑ j ∈ s, p j) = 1 ∧
  E s p (fun j => h j) = 12 ∧
  E s p (fun j => (h j:ℝ)^2) = 147 ∧
  E s p (fun j => (h j:ℝ)^3) = 3669/2 ∧
  E s p (fun j => (h j:ℝ)^4) = 186261/8 ∧
  E s p (fun j => (h j:ℝ)^5) = 2400531/8 + 524160*d

theorem falling (s : Finset ι) (p : ι → ℝ) (h : ι → ℕ) (d : ℝ) (ha : audits s p h d) :
    E s p (fun j => let x : ℝ := h j; x*(x-1)*(x-2)*(x-3)*(x-4)) =
      524160*((3/4:ℝ)^5+d) := by
  obtain ⟨_,a,b,c,e,f⟩ := ha
  unfold E at *
  calc
    _ = (∑ j ∈ s, p j*(h j:ℝ)^5) - 10*(∑ j ∈ s, p j*(h j:ℝ)^4)
        + 35*(∑ j ∈ s, p j*(h j:ℝ)^3) - 50*(∑ j ∈ s, p j*(h j:ℝ)^2)
        + 24*(∑ j ∈ s, p j*(h j:ℝ)) := by
          simp only [Finset.mul_sum, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
          apply Finset.sum_congr rfl
          intros
          ring
    _ = _ := by linarith

theorem bounds (s : Finset ι) (p : ι → ℝ) (h : ι → ℕ) (d : ℝ)
    (hp : ∀ j ∈ s, 0 ≤ p j) (ha : audits s p h d) :
    63/2 - 524160*d ≤ 294840*E s p (fun j => lost (h j)) ∧
    135/4 - 524160*d ≤ 336960*E s p (fun j => lost (h j)) := by
  obtain ⟨a,b,c,e,f,g⟩ := ha
  unfold E at *
  have aux (k : ℝ) (F : ℝ → ℝ) (u : ∀ n : ℕ, k*lost n ≤ F n) :
      k*(∑ j ∈ s, p j*lost (h j)) ≤ ∑ j ∈ s, p j*F (h j) := by
    rw [Finset.mul_sum]
    apply Finset.sum_le_sum
    intro j hj
    rw [mul_left_comm]
    exact mul_le_mul_of_nonneg_left (u (h j)) (hp j hj)
  constructor
  · have K := aux (-294840) A (fun n => (barriers n).1)
    have v : (∑ j ∈ s, p j*A (h j)) =
        (∑ j ∈ s, p j*(h j:ℝ)^5) - 63*(∑ j ∈ s, p j*(h j:ℝ)^4)
        + 1577*(∑ j ∈ s, p j*(h j:ℝ)^3) - 19593*(∑ j ∈ s, p j*(h j:ℝ)^2)
        + 120726*(∑ j ∈ s, p j*(h j:ℝ)) - 294840*(∑ j ∈ s, p j) := by
          simp only [Finset.mul_sum, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
          apply Finset.sum_congr rfl
          intros
          unfold A
          ring
    linarith
  · have K := aux (-336960) B (fun n => (barriers n).2)
    have v : (∑ j ∈ s, p j*B (h j)) =
        (∑ j ∈ s, p j*(h j:ℝ)^5) - 65*(∑ j ∈ s, p j*(h j:ℝ)^4)
        + 1675*(∑ j ∈ s, p j*(h j:ℝ)^3) - 21375*(∑ j ∈ s, p j*(h j:ℝ)^2)
        + 134964*(∑ j ∈ s, p j*(h j:ℝ)) - 336960*(∑ j ∈ s, p j) := by
          simp only [Finset.mul_sum, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
          apply Finset.sum_congr rfl
          intros
          unfold B
          ring
    linarith

theorem exact_five (s : Finset ι) (p : ι → ℝ) (h : ι → ℕ)
    (hp : ∀ j ∈ s, 0 ≤ p j) (ha : audits s p h 0) :
    1/9360 ≤ E s p (fun j => lost (h j)) := by
  linarith [(bounds s p h 0 hp ha).1]

theorem perfect_majority (s : Finset ι) (p : ι → ℝ) (h : ι → ℕ) (d : ℝ)
    (hp : ∀ j ∈ s, 0 ≤ p j) (ha : audits s p h d)
    (win : E s p (fun j => lost (h j)) = 0) : 3/46592 ≤ d := by
  linarith [(bounds s p h d hp ha).2]

theorem cross (e d : ℝ)
    (a : 63/2 - 524160*d = 294840*e) (b : 135/4 - 524160*d = 336960*e) :
    e=1/18720 ∧ d=1/33280 := by
  constructor <;> linarith

def five : ℕ → ℝ
  | 0 => 1/9360
  | 9 => 521/2880
  | 12 => 7/12
  | 13 => 21/832
  | 14 => 9/80
  | 15 => 47/480
  | _ => 0

theorem five_model :
    (∀ i ∈ ({0, 9, 12, 13, 14, 15} : Finset ℕ), 0 ≤ five i) ∧
    audits {0, 9, 12, 13, 14, 15} five id (0) ∧
    E {0, 9, 12, 13, 14, 15} five (fun j => lost j) = 1/9360 := by
  constructor
  · intro i hi
    simp only [Finset.mem_insert, Finset.mem_singleton] at hi
    rcases hi with rfl | rfl | rfl | rfl | rfl | rfl <;> norm_num [five]
  · norm_num [audits,E,Finset.sum_insert,five,lost]

def bend : ℕ → ℝ
  | 0 => 1/18720
  | 9 => 107/576
  | 12 => 49/96
  | 13 => 147/832
  | 15 => 61/480
  | _ => 0

theorem bend_model :
    (∀ i ∈ ({0, 9, 12, 13, 15} : Finset ℕ), 0 ≤ bend i) ∧
    audits {0, 9, 12, 13, 15} bend id (1/33280) ∧
    E {0, 9, 12, 13, 15} bend (fun j => lost j) = 1/18720 := by
  constructor
  · intro i hi
    simp only [Finset.mem_insert, Finset.mem_singleton] at hi
    rcases hi with rfl | rfl | rfl | rfl | rfl <;> norm_num [bend]
  · norm_num [audits,E,Finset.sum_insert,bend,lost]

def sure : ℕ → ℝ
  | 9 => 85/448
  | 12 => 15/32
  | 13 => 15/64
  | 15 => 3/32
  | 16 => 3/224
  | _ => 0

theorem sure_model :
    (∀ i ∈ ({9, 12, 13, 15, 16} : Finset ℕ), 0 ≤ sure i) ∧
    audits {9, 12, 13, 15, 16} sure id (3/46592) ∧
    E {9, 12, 13, 15, 16} sure (fun j => lost j) = 0 := by
  constructor
  · intro i hi
    simp only [Finset.mem_insert, Finset.mem_singleton] at hi
    rcases hi with rfl | rfl | rfl | rfl | rfl <;> norm_num [sure]
  · norm_num [audits,E,Finset.sum_insert,sure,lost]

#print axioms pair
#print axioms barriers
#print axioms falling
#print axioms bounds
#print axioms exact_five
#print axioms perfect_majority
#print axioms cross
#print axioms five_model
#print axioms bend_model
#print axioms sure_model
end
end Vote
