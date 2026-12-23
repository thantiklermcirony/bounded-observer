import Mathlib.Topology.Instances.RealVectorSpace
import Mathlib.Basic.Complex.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Abel

namespace Contact
open Complex

theorem circle (a b : ℝ) :
    a^2+b^2 + ((a-1)^2+b^2) = 1 ↔ a^2+b^2 = a := by
  constructor <;> intro h <;> linarith

theorem pole (a b : ℝ) (h : a^2+b^2 = a) (zero : a = 0) : b = 0 := by
  subst a
  nlinarith

theorem reactance (a b : ℝ) (h : a^2+b^2 = a) (ha : a ≠ 0) :
    ∃! x : ℝ, a - x*b = 1 ∧ b + x*a = 0 := by
  refine ⟨-b/a,?_,?_⟩
  · have e : (-b/a)*a = -b := div_mul_cancel₀ _ ha
    constructor
    · apply mul_right_cancel₀ ha
      linear_combination h - b*e
    · rw [e,add_neg_cancel]
  · intro y hy
    apply (eq_div_iff ha).mpr
    linarith [hy.2]

theorem denominator (x : ℝ) : (1 + I*(x : ℂ)) ≠ 0 := by
  intro h
  have e := congrArg Complex.re h
  simp at e

theorem transmission (x : ℝ) (a b : ℂ) (h : (1+I*(x:ℂ))*b=a) :
    b=a/(1+I*(x:ℂ)) := by
  apply (eq_div_iff (denominator x)).mpr
  rw [mul_comm]
  exact h

theorem matching (k x a b c d : ℂ) (join : a+b=c+d)
    (shift : a-c=I*x*(a+b)) :
    I*k*((c-d)-(a-b))=2*k*x*(a+b) := by
  have h : (c-d)-(a-b) = -2*(I*x*(a+b)) := by
    linear_combination join - 2*shift
  rw [h]
  calc
    _ = -2*I^2*k*x*(a+b) := by ring
    _ = _ := by rw [Complex.I_sq]; ring

theorem point (x y : ℂ) :
    (1+I*x)*(1+I*y) - (I*x)*(I*y) = 1+I*(x+y) := by ring

theorem separated (x y phase : ℂ) :
    (1+I*x)*(1+I*y) - phase*(I*x)*(I*y) =
      1+I*(x+y)+(phase-1)*x*y := by
  linear_combination x*y*(1-phase)*Complex.I_sq

variable {A : Type} [AddCommGroup A]

def move (X : A →+ A) (p : A × A) : A × A :=
  (p.1 - X (p.1+p.2), p.2 + X (p.1+p.2))

theorem preserve (X : A →+ A) (p : A × A) :
    (move X p).1 + (move X p).2 = p.1 + p.2 := by
  unfold move
  dsimp
  abel

theorem cascade (X Y : A →+ A) (p : A × A) :
    move Y (move X p) = move (X+Y) p := by
  change ((move X p).1 - Y ((move X p).1+(move X p).2),
    (move X p).2 + Y ((move X p).1+(move X p).2)) = _
  rw [preserve]
  unfold move
  simp only [AddMonoidHom.add_apply]
  apply Prod.ext <;> dsimp <;> abel

theorem reversible (X : A →+ A) (p : A × A) :
    move (-X) (move X p) = p := by
  rw [cascade,add_neg_cancel]
  simp [move]

theorem strength {F : Type} [AddCommGroup F] [Module ℝ F] [TopologicalSpace F]
    [ContinuousSMul ℝ F] [T2Space F] (X : ℝ → F) (cont : Continuous X)
    (join : ∀ x y, X (x+y) = X x + X y) (s : ℝ) :
    X s = s • X 1 := by
  have atZero : X 0 = 0 := by
    have q := join 0 0
    rw [zero_add] at q
    exact (add_left_cancel (show X 0 + X 0 = X 0 + 0 by rw [← q,add_zero]))
  let f : ℝ →+ F := ⟨⟨X,atZero⟩,join⟩
  have h := map_real_smul f cont s 1
  rw [smul_eq_mul,mul_one] at h
  exact h


theorem inverseSum {R : Type} [Ring R] (t u a b : R)
    (right : t*a=1) (left : b*u=1) (unit : u*t+u*t=u+t) :
    a+b = 1+1 := by
  have e := congrArg (fun y => b*y*a) unit
  rw [mul_add,add_mul,mul_add,add_mul,← mul_assoc b u t,left,
    one_mul,right,one_mul,mul_assoc b t a,right,mul_one] at e
  exact e.symm

theorem reflection {R : Type} [Ring R] (t x : R)
    (right : t*(1+x)=1) : t-1 = -(t*x) := by
  rw [mul_add,mul_one] at right
  rw [← right]
  abel

theorem circlePhase (a b : ℝ) (h : a^2+b^2=a) :
    (2*a-1)^2 + (2*b)^2 = 1 := by
  linear_combination 4*h

#print axioms circle
#print axioms pole
#print axioms reactance
#print axioms denominator
#print axioms transmission
#print axioms matching
#print axioms point
#print axioms separated
#print axioms preserve
#print axioms cascade
#print axioms reversible
#print axioms strength
#print axioms inverseSum
#print axioms reflection
#print axioms circlePhase

end Contact
