import Mathlib.LinearAlgebra.Matrix.Notation
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/-! The fixed K4 bond identity, its propagation after reduction and
    the integer obstruction to deterministic separation. -/
namespace Congruence349

def B : Matrix (Fin 6) (Fin 4) ℤ :=
  !![1,-1,0,0;1,0,-1,0;1,0,0,-1;0,1,-1,0;0,1,0,-1;0,0,1,-1]

def swap23 : Fin 6 → Fin 6 := ![0,1,3,2,4,5]
def sign : Fin 6 → ℤ := ![1,-1,1,1,-1,1]
def block (i j : Fin 6) : ℤ :=
  (if i = j then 8 else 0) - (B i 0 * B j 0 + B i 1 * B j 1 +
    B i 2 * B j 2 + B i 3 * B j 3)

set_option maxRecDepth 4000 in
set_option maxHeartbeats 800000 in
theorem bond :
    ∀ i j : Fin 6, block (swap23 i) (swap23 j) + sign i * sign j * block i j =
    if i = j then 12 else 0 := by decide

variable {E : Type*} [AddCommGroup E]

/-- The mod-three equations after incorporating any commuting plate in each step. -/
theorem propagate (D : E →+ E) (S T : ℕ → E →+ E)
    (a b : ℕ → E) (init : b 0 = D (a 0))
    (left : ∀ n, a (n+1) = S n (a n)) (right : ∀ n, b (n+1) = T n (b n))
    (anti : ∀ n x, T n (D x) = - D (S n x)) (n : ℕ) :
    b n = D (a n) ∨ b n = -D (a n) := by
  induction n with
  | zero => exact Or.inl init
  | succ n ih =>
    rw [left,right]
    rcases ih with h|h
    · right; rw [h,anti]
    · left; rw [h,map_neg,anti,neg_neg]

theorem three (n : ℕ) : ∃ z : ℤ, (64:ℤ)^n = 1 + 3*z := by
  induction n with
  | zero => exact ⟨0,by ring⟩
  | succ n ih =>
    obtain ⟨z,h⟩ := ih
    exact ⟨64*z+21,by rw [pow_succ,h];ring⟩

theorem square_gap {x y u v : ℤ} (a b : ℤ)
    (hx : u = x + 3*a) (hy : v = y + 3*b) :
    ∃ k : ℤ, (u^2+v^2)-(x^2+y^2) = 3*k := by
  exact ⟨2*a*x+3*a^2+2*b*y+3*b^2,by rw [hx,hy];ring⟩

theorem impossible (n : ℕ) (x y u v : ℤ)
    (h : ∃ k : ℤ, (u^2+v^2)-(x^2+y^2) = 3*k) :
    (x^2+y^2 = 0 → u^2+v^2 ≠ (64:ℤ)^n) ∧
    (u^2+v^2 = 0 → x^2+y^2 ≠ (64:ℤ)^n) := by
  obtain ⟨k,hk⟩ := h
  obtain ⟨l,hl⟩ := three n
  constructor
  · intro a b;rw [a,b,hl] at hk;omega
  · intro a b;rw [a,b,hl] at hk;omega

end Congruence349
#print axioms Congruence349.bond
#print axioms Congruence349.propagate
#print axioms Congruence349.three
#print axioms Congruence349.square_gap
#print axioms Congruence349.impossible
