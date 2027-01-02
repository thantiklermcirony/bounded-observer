import Mathlib.Basic.Complex.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Ring

namespace Mobile
open Finset
variable {A : Type} [Fintype A]
abbrev Pair (A : Type) := A → Bool → Bool → ℂ
abbrev Bit (A : Type) := A → Bool → ℂ

def code (v : Bit A) : Pair A := fun x a b => v x (xor a b)
def quiet (w : A → ℂ) : Pair A :=
  fun x a b => if a = b then if a then -w x else w x else 0

def joined (v : Bit A) (w : A → ℂ) : Pair A :=
  fun x a b => code v x a b + quiet w x a b

def single (S : A → A → ℂ) (w : A → ℂ) (x : A) : ℂ :=
  ∑ y, S x y * w y
def logical (S T : A → A → ℂ) (v : Bit A) (x : A) (b : Bool) : ℂ :=
  ∑ y, (S x y * v y b + 2 * T x y * v y (!b))
def both (S T : A → A → ℂ) (p : Pair A) (x : A) (a b : Bool) : ℂ :=
  ∑ y, (S x y * p y a b + T x y * (p y (!a) b + p y a (!b)))

variable (S T : A → A → ℂ) (v : Bit A) (w : A → ℂ)

omit [Fintype A] in
theorem swap (x : A) (a b : Bool) : joined v w x a b = joined v w x b a := by
  cases a <;> cases b <;> simp [joined,code,quiet]

omit [Fintype A] in
theorem blank (x : A) (a b : Bool) :
    joined (fun y c => if c then 0 else w y) w x a b =
      if a || b then 0 else 2*w x := by
  cases a <;> cases b <;> simp [joined,code,quiet]
  ring

theorem split :
    both S T (joined v w) = joined (logical S T v) (single S w) := by
  funext x a b
  cases a <;> cases b <;>
    simp [both,joined,logical,single,code,quiet,← Finset.sum_neg_distrib,
      ← Finset.sum_add_distrib] <;>
    apply Finset.sum_congr rfl <;> intro y _ <;> ring

theorem powers (n : ℕ) :
    (both S T)^[n] (joined v w) =
    joined ((logical S T)^[n] v) ((single S)^[n] w) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [Function.iterate_succ_apply', ih, split, Function.iterate_succ_apply',
      Function.iterate_succ_apply']

theorem blocked (closed : A → Prop) (init : ∀ x, ¬ closed x → w x = 0)
    (hold : ∀ x y, ¬ closed x → closed y → S x y = 0)
    (n : ℕ) (x : A) (hx : ¬ closed x) : (single S)^[n] w x = 0 := by
  induction n generalizing x with
  | zero => exact init x hx
  | succ n ih =>
    rw [Function.iterate_succ_apply', single]
    apply sum_eq_zero
    intro y _
    by_cases h : closed y
    · rw [hold x y hx h, zero_mul]
    · rw [ih y h, mul_zero]

theorem outside (closed : A → Prop) (init : ∀ x, ¬ closed x → w x = 0)
    (hold : ∀ x y, ¬ closed x → closed y → S x y = 0)
    (n : ℕ) (x : A) (hx : ¬ closed x) (a b : Bool) :
    ((both S T)^[n] (joined v w)) x a b = code ((logical S T)^[n] v) x a b := by
  rw [powers, joined, quiet, blocked S w closed init hold n x hx]
  simp

end Mobile

#print axioms Mobile.swap
#print axioms Mobile.blank
#print axioms Mobile.split
#print axioms Mobile.powers
#print axioms Mobile.blocked
#print axioms Mobile.outside
