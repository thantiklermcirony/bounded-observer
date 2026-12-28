import Mathlib.Basic.Real.Basic
import Mathlib.LinearAlgebra.Matrix.Notation
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! Operator echo and finite arithmetic checks. J is a self-inverse half period.
    Independence from an inner product is intentional for these polynomial identities. -/
namespace Echo350

section Operators
variable {R : Type*} [Ring R] (J P : R)

def r := 1 - 2 * P
def echo := J * r P * J * r P * J

theorem invol (hp : P*P=P) : r P * r P = 1 := by
  unfold r
  simp only [two_mul,sub_mul,mul_sub,add_mul,mul_add,one_mul,mul_one,hp]
  noncomm_ring

theorem undo (hj : J*J=1) (hp : P*P=P) : echo J P * echo J P = 1 := by
  have h := invol P hp
  unfold echo
  simp only [mul_assoc]
  have a (x : R) : J * (J*x) = x := by rw [← mul_assoc,hj,one_mul]
  have b (x : R) : r P * (r P*x) = x := by rw [← mul_assoc,h,one_mul]
  rw [a,b,a,b,hj]

theorem compressed (hj : J*J=1) (hp : P*P=P) :
    P * echo J P * P = 4 * (P*J*P)^3 - 3 * (P*J*P) := by
  have b (x : R) : P * (P*x) = P*x := by rw [← mul_assoc,hp]
  unfold echo r
  simp only [pow_succ,pow_zero, two_mul, mul_one,one_mul, sub_mul,mul_sub, add_mul,
    mul_add,mul_assoc,b,hp,hj]
  noncomm_ring
end Operators

def star : Matrix (Fin 3) (Fin 3) ℤ := !![0,-1,-1;-1,0,-1;-1,-1,0]
def tri : Matrix (Fin 3) (Fin 3) ℤ := !![0,-1,1;-1,0,-1;1,-1,0]
def path : Matrix (Fin 3) (Fin 3) ℤ := !![0,1,0;1,0,1;0,1,0]

def prod (A B : Matrix (Fin 3) (Fin 3) ℤ) (i j : Fin 3) :=
  A i 0 * B 0 j + A i 1 * B 1 j + A i 2 * B 2 j

def cubic (A : Matrix (Fin 3) (Fin 3) ℤ) (i j : Fin 3) :=
  prod (Matrix.of (prod A A)) A i j - 3 * A i j

set_option maxHeartbeats 600000 in
set_option maxRecDepth 4000 in
theorem marked : ∀ i j : Fin 3,
    cubic star i j = (if i = j then -2 else 0) ∧
    cubic tri i j = (if i = j then 2 else 0) ∧
    cubic path i i = 0 := by decide

theorem mixer (x y : ℝ) (norm : x^2 + y^2 = 1) :
    ((-x^2+y^2)^2 = 1-4*x^2*y^2) ∧ ((x^2+y^2)^2=1) := by
  constructor
  · linear_combination (x^2 + y^2 + 1) * norm
  · rw [norm];norm_num


/-- On a real return amplitude, the two sign reflections give the cubic. -/
noncomputable def mark (c r : ℝ) : ℝ :=
  let x := (c+r)/2
  (x * (4*x^2-3))^2

theorem plus_minus {c : ℝ} (h : c = -1 ∨ c = 0 ∨ c = 1) :
    (mark c 1,mark c (-1)) =
      (1 + c*(1-c)/2,1 - c*(1+c)/2) ∧
    mark c 1 * (mark c 1 - 1) = 0 ∧ mark c (-1) * (mark c (-1)-1) = 0 := by
  rcases h with h|h|h <;> subst c <;> norm_num [mark]

theorem read_tree {c : ℝ} (h : c = -1 ∨ c = 0 ∨ c = 1) :
    48 + mark c 1 + 2 * mark c (-1) = 51 - (c + 3*c^2)/2 := by
  rcases h with h|h|h <;> subst c <;> norm_num [mark]

/-- The determinant times 16 for diagonal 3/2 and off-diagonal a/4,b/4,d/4. -/
noncomputable def mass (a b d : ℝ) := 16*((3/2)^3 + 2*(a/4)*(b/4)*(d/4)
    - (3/2)*((a/4)^2 + (b/4)^2 + (d/4)^2))

theorem from_incidence (a b d : ℝ)
    (h : a*b*d = 1 ∨ a*b*d = 0 ∨ a*b*d = -1)
    (adj : a^2+b^2+d^2 = 2+(a*b*d)^2) :
    mass a b d = 48 + mark (-(a*b*d)) 1 + 2*mark (-(a*b*d)) (-1) := by
  have j : -(a*b*d) = -1 ∨ -(a*b*d) = 0 ∨ -(a*b*d) = 1 := by
    rcases h with h|h|h <;> rw [h] <;> norm_num
  rw [read_tree j]
  unfold mass
  linear_combination (-3/2 : ℝ) * adj

end Echo350
#print axioms Echo350.invol
#print axioms Echo350.undo
#print axioms Echo350.compressed
#print axioms Echo350.marked
#print axioms Echo350.mixer
#print axioms Echo350.plus_minus
#print axioms Echo350.read_tree
#print axioms Echo350.from_incidence
