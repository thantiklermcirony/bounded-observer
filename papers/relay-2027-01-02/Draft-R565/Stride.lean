import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Data.Nat.Basic

/-! The infinite part of the sign certificate. A predicate on a commutative
ring models coefficientwise nonnegativity. The finite inputs are separate. -/
namespace BulkSign
variable {R : Type*} [CommRing R]

structure Cone (R : Type*) [CommRing R] where
  good : R → Prop
  add : ∀ {x y}, good x → good y → good (x+y)
  mul : ∀ {x y}, good x → good y → good (x*y)
  half : ∀ {x}, good (2*x) → good x

def lucas (a b : R) : ℕ → R
  | 0 => 2
  | 1 => a
  | n+2 => a * lucas a b (n+1) - b * lucas a b n

lemma plus_two (a b : R) (k : ℕ) :
    lucas a b (k+2) = a * lucas a b (k+1) - b * lucas a b k := by
  rw [lucas]

theorem product (a b : R) (m k : ℕ) :
    lucas a b m * lucas a b (m+k) =
      lucas a b (2*m+k) + b^m * lucas a b k := by
  induction m using Nat.twoStepInduction generalizing k with
  | zero =>
    simp only [Nat.zero_add, Nat.mul_zero, lucas, pow_zero]
    ring
  | one =>
    rw [show 2*1+k=k+2 by omega, show 1+k=k+1 by omega, plus_two a b k,
        show lucas a b 1 = a by rfl, pow_one]
    ring
  | more n h0 h1 =>
    rw [plus_two a b n, sub_mul, mul_assoc, mul_assoc b,
      show n+2+k=n+1+(k+1) by omega, h1,
      show n+1+(k+1)=n+(k+2) by omega, h0,
      show 2*(n+2)+k=2*n+(k+2)+2 by omega, plus_two a b (2*n+(k+2)),
      show 2*(n+1)+(k+1)=2*n+(k+2)+1 by omega, plus_two a b k]
    ring

def delta (a b : R) (m k : ℕ) : R :=
  2 * lucas a b (m+k) - lucas a b m * lucas a b k

theorem difference (a b : R) (m k : ℕ) :
    delta a b m (m+k) = lucas a b (2*m+k) - b^m * lucas a b k := by
  unfold delta
  rw [product, show m+(m+k)=2*m+k by omega]
  ring

theorem advance (C : Cone R) (a b : R) (m n : ℕ)
    (p : C.good (lucas a b m)) (q : C.good (delta a b m m))
    (x : C.good (lucas a b n)) (y : C.good (delta a b m n)) :
    C.good (lucas a b (m+n)) ∧ C.good (delta a b m (m+n)) := by
  constructor
  · apply C.half
    have eq : 2 * lucas a b (m+n) =
        delta a b m n + lucas a b m * lucas a b n := by unfold delta; ring
    rw [eq]
    exact C.add y (C.mul p x)
  · apply C.half
    have eq : 2 * delta a b m (m+n) = delta a b m m * lucas a b n +
        lucas a b m * delta a b m n := by
      rw [difference, show delta a b m m = lucas a b m ^ 2 - 4*b^m by
        have h := difference a b m 0
        rw [Nat.add_zero, Nat.add_zero, show lucas a b 0 = 2 by rfl] at h
        rw [h, show 2*m=m+m by omega]
        have h' := product a b m 0
        rw [Nat.add_zero, Nat.add_zero, show lucas a b 0 = 2 by rfl, show 2*m=m+m by omega] at h'
        rw [show lucas a b (m+m) = lucas a b m * lucas a b m - b^m * 2 from
          eq_sub_of_add_eq h'.symm]
        ring]
      unfold delta
      rw [mul_sub (lucas a b m), mul_left_comm (lucas a b m) 2, product]
      ring
    rw [eq]
    exact C.add (C.mul q x) (C.mul p y)

theorem all_degrees (C : Cone R) (a b : R) (m : ℕ) (hm : 0 < m)
    (start : ∀ k < m, C.good (lucas a b (m+k)) ∧
       C.good (lucas a b (2*m+k) - b^m * lucas a b k))
    (n : ℕ) (hn : m ≤ n) :
    C.good (lucas a b n) ∧ C.good (delta a b m n) := by
  have base (k : ℕ) (hk : k < m) :
      C.good (lucas a b (m+k)) ∧ C.good (delta a b m (m+k)) := by
    rw [difference]
    exact start k hk
  have u := base 0 hm
  rw [Nat.add_zero] at u
  induction n using Nat.strong_induction_on with
  | ind n ih =>
    by_cases h : n < 2*m
    · simpa [Nat.add_sub_of_le hn] using base (n-m) (by omega)
    · obtain ⟨x,y⟩ := ih (n-m) (by omega) (by omega)
      simpa [Nat.add_sub_of_le hn] using advance C a b m (n-m) u.1 u.2 x y
end BulkSign

#print axioms BulkSign.product
#print axioms BulkSign.difference
#print axioms BulkSign.advance
#print axioms BulkSign.all_degrees
