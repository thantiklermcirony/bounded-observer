import Mathlib
open Finset
namespace Period
variable {α : Type*}

theorem march (s : ℕ → α) (nextStep : ∀ i j, s i=s j → s (i+1)=s (j+1))
    (i j : ℕ) (start : s i=s j) (k : ℕ) : s (i+k)=s (j+k) := by
  induction k with
  | zero => exact start
  | succ n ih => exact nextStep _ _ ih

theorem shift (s : ℕ → α) {p : ℕ} (period : ∀ i, s (i+p)=s i)
    (k n : ℕ) : s (n+p*k)=s n := by
  induction k with
  | zero => simp
  | succ k ih => rw [Nat.mul_succ, ← Nat.add_assoc, period, ih]

theorem bounded [Fintype α] (s : ℕ → α) {p : ℕ} (hp : 0 < p)
    (period : ∀ i, s (i+p)=s i)
    (step : ∀ i j, s i=s j → s (i+1)=s (j+1)) :
    ∃ t : ℕ, 0<t ∧ t≤Fintype.card α ∧ ∀ n, s (n+t)=s n := by
  obtain ⟨a,b,ne,h⟩ := Fintype.exists_ne_map_eq_of_card_lt
    (fun i : Fin (Fintype.card α+1) => s i.val) (by simp)
  have H : ∃ i j, i<j ∧ j≤Fintype.card α ∧ s i=s j := by
    have hh : a.val ≠ b.val := fun t => ne (Fin.ext t)
    rcases lt_or_gt_of_ne hh with h1|h1
    · exact ⟨_,_,h1,Nat.le_of_lt_succ b.isLt,h⟩
    · exact ⟨_,_,h1,Nat.le_of_lt_succ a.isLt,h.symm⟩
  obtain ⟨i,j,hij,hj,he⟩ := H
  refine ⟨j-i, by omega, by omega, ?_⟩
  intro n
  have le : i ≤ p*i := by simpa using Nat.mul_le_mul_right i hp
  have m := march s step i j he (n+p*i-i)
  rw [show i+(n+p*i-i)=n+p*i by omega,
      show j+(n+p*i-i)=(n+(j-i))+p*i by omega,shift s period,shift s period] at m
  exact m.symm

theorem repeats (f : ℕ → ℤ) {p : ℕ} (period : ∀ i, f (i+p)=f i)
    (k : ℕ) : ∑ i ∈ range (p*k), f i = (k:ℤ)*∑ i ∈ range p, f i := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Nat.mul_succ,sum_range_add,ih]
    simp only [show ∀ i, f (p*k+i)=f i from fun i => by rw [Nat.add_comm,shift f period],
      Nat.cast_succ,add_mul,one_mul]

theorem net (f : ℕ → ℤ) {p t : ℕ}
    (a : ∀ i, f (i+p)=f i) (b : ∀ i, f (i+t)=f i)
    (unit : ∑ i ∈ range p, f i = 1) : p ∣ t := by
  have h := repeats f a t
  rw [Nat.mul_comm,repeats f b,unit,mul_one] at h
  exact_mod_cast (show (p:ℤ) ∣ (t:ℤ) from ⟨_,h.symm⟩)

theorem predictor (x y : ℤ) (r : ℝ) (a : |(x:ℝ)-r| < 1/2)
    (b : |(y:ℝ)-r| < 1/2) : x=y := by
  rw [abs_lt] at a b
  have h : (x:ℝ)<y+1 := by linarith
  have k : (y:ℝ)<x+1 := by linarith
  have h1 : x<y+1 := by exact_mod_cast h
  have k1 : y<x+1 := by exact_mod_cast k
  omega

end Period

#print axioms Period.march
#print axioms Period.shift
#print axioms Period.bounded
#print axioms Period.repeats
#print axioms Period.net
#print axioms Period.predictor
