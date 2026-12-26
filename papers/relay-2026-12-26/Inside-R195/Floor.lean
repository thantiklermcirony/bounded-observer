import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Algebra.Group.Hom.Defs
import Mathlib.Tactic.Linarith

namespace Floor
variable {Q P : Type*} [AddCommGroup Q] [AddCommGroup P]
variable {F : Q → P → ℝ}

def Pool (F : Q → P → ℝ) : Prop :=
  ∀ a b p k, F (a+b) (p+k) ≤ F a p + F b k

def Fits (F : Q → P → ℝ) (a : Q) (v : P) (s m : ℝ) : Prop :=
  ∀ n : ℕ, (n:ℝ)*s ≤ F a (n • v) ∧ F a (n • v) ≤ (n:ℝ)*s + m

def Reads (F : Q → P → ℝ) (a : Q) (u : P →+ ℝ) : Prop :=
  ∃ l : ℝ, ∀ p, l ≤ F a p - u p

theorem slope {x y c : ℝ} (h : ∀ n : ℕ, (n:ℝ)*x ≤ (n:ℝ)*y+c) : x ≤ y := by
  by_contra! bad
  obtain ⟨n,hn⟩ := exists_nat_gt (c / (x-y))
  have r := (div_lt_iff₀ (sub_pos.mpr bad)).mp hn
  linarith only [h n,r]

theorem shift (pool : Pool F) (a b : Q) (p : P) :
    F a p ≤ F b p + F (a-b) 0 := by
  simpa only [show b + (a-b) = a from add_sub_cancel b a, add_zero] using pool b (a-b) p 0

theorem finite (pool : Pool F) {a b : Q} {v : P} {s t m k : ℝ}
    (first : Fits F a v s m) (second : Fits F b v t k) (n : ℕ) :
    (n:ℝ)*s ≤ (n:ℝ)*t + (k + F (a-b) 0) := by
  linarith only [(first n).1, (second n).2, shift pool a b (n • v)]

theorem shared (pool : Pool F) {a b : Q} {v : P} {s t m k : ℝ}
    (first : Fits F a v s m) (second : Fits F b v t k) : s = t :=
  le_antisymm (slope (finite pool first second)) (slope (finite pool second first))

theorem repeated (pool : Pool F) (p : P) (n : ℕ) :
    F 0 ((n+1) • p) ≤ ((n:ℝ)+1) * F 0 p := by
  induction n with
  | zero => simp [one_nsmul]
  | succ n ih =>
    have s := pool 0 0 ((n+1) • p) p
    rw [zero_add,← succ_nsmul] at s
    rw [Nat.cast_succ]
    linarith only [ih,s]

theorem neutral (pool : Pool F) (a : Q) (u : P →+ ℝ) :
    Reads F a u ↔ ∀ p, u p ≤ F 0 p := by
  constructor
  · rintro ⟨l,low⟩ p
    apply slope (c:=F 0 p + F (a-0) 0 - u p - l)
    intro n
    have b := low ((n+1) • p)
    rw [map_nsmul, nsmul_eq_mul, Nat.cast_add, Nat.cast_one] at b
    linarith only [b,shift pool a 0 ((n+1) • p),repeated pool p n]
  · intro h
    refine ⟨-F (0-a) 0, fun p => ?_⟩
    linarith only [h p,shift pool 0 a p]

theorem oneAnchor (pool : Pool F) (a b : Q) (u : P →+ ℝ) (s : P → ℝ)
    (edge : ∀ p, ∃ m, Fits F b p (s p) m) :
    Reads F a u ↔ ∀ p, u p ≤ s p := by
  rw [neutral pool a, ← neutral pool b]
  constructor
  · rintro ⟨l,low⟩ p
    obtain ⟨m,k⟩ := edge p
    apply slope (c:=m-l)
    intro n
    have v := low (n • p)
    rw [map_nsmul,nsmul_eq_mul] at v
    linarith only [v,(k n).2]
  · intro h
    refine ⟨0,fun p => ?_⟩
    obtain ⟨m,k⟩ := edge p
    have z := (k 1).1
    rw [one_nsmul,Nat.cast_one,one_mul] at z
    linarith only [z,h p]

theorem evenOdd {a b x y : ℝ} (pos : a+x = b+y) (neg : -a+x = -b+y) :
    a = b ∧ x = y := by
  constructor <;> linarith

end Floor

#print axioms Floor.slope
#print axioms Floor.shift
#print axioms Floor.finite
#print axioms Floor.shared
#print axioms Floor.repeated
#print axioms Floor.neutral
#print axioms Floor.oneAnchor
#print axioms Floor.evenOdd
