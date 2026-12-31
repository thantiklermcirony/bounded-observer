import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Abel
import Mathlib.Tactic.NormNum

/-! Algebra for the stationary comparator and its ten frequencies. -/
namespace Static477

section
variable {A : Type*} [Ring A]

theorem opposite (Y C : A) (comm : Y*C = C*Y)
    (sq : Y*Y = 6) (invol : C*C = 1) :
    (Y-C-C)*(Y-C-C) = (6+1+1+1+1) - (Y*C+Y*C+Y*C+Y*C) := by
  simp only [sub_mul,mul_sub,sq,invol,comm]
  abel

theorem reverse (X Z B D : A)
    (anti : B*D = -(D*B)) (cross : X*Z = -(Z*X))
    (xz : Commute X D) (zb : Commute Z B) :
    (B*X)*(D*Z) = (D*Z)*(B*X) := by
  have e : ∀ (a b c d : A), Commute b c →
      (a*b)*(c*d) = (a*c)*(b*d) := by
    intro a b c d h
    rw [←mul_assoc, mul_assoc a b c,h.eq,←mul_assoc,mul_assoc]
  rw [e B X D Z xz,e D Z B X zb,anti,cross,neg_mul_neg]
end

theorem dispersion (h w : ℝ) (s : h^2=5) :
    ((7-3*w)/3)^2+(h/3)^2 = 6-14*w/3+w^2 := by
  nlinarith

theorem equal_modes : (6:ℚ)-14*2/3+2^2=2/3 ∧
    (6:ℚ)-14*(-2)/3+(-2)^2=58/3 := by norm_num

theorem pair_product (a b : ℝ) :
    ((a+b)^2-256)*((a-b)^2-256) =
    (a^2+b^2-256)^2-4*a^2*b^2 := by ring

theorem trace_product (a b : ℝ) :
    ((a+b)/8)*((a-b)/8)=(a^2-b^2)/64 := by ring

theorem double_angle (x y : ℝ) (s : x^2 + y^2 = 1) :
    x*x-y*y=2*x^2-1 := by nlinarith

theorem mixed_angle (a b c d x : ℝ) (s : a*b+c*d=x) :
    a*b-c*d=2*a*b-x := by linarith

theorem pointer_sign (a b : ℝ) :
    (1-a*b)/2 - (1+a*b)/2 = -(a*b) := by ring

theorem joint_lower (x y a b : ℝ) (p : a ≤ x) (q : b ≤ y)
    (h : 0 ≤ a+b) : ((a+b)/2)^2 ≤ ((x+y)/2)^2 := by
  apply sq_le_sq'
  · linarith
  · linarith

theorem copy_twice (a b : Bool) : xor (xor a b) b = a := by
  cases a <;> cases b <;> decide

theorem single_unknown (u v w z : ℝ)
    (a : u+v=w+z) (b : u+w=v+z) : u=z ∧ v=w := by
  constructor <;> linarith

theorem joint_unknown (u v w z : ℝ)
    (a : u+v=w+z) (b : u+w=v+z)
    (c : u+v+w+z=1) (d : 0 ≤ v) :
    u ≤ 1/2 ∧ z ≤ 1/2 := by
  constructor <;> linarith

theorem single_leak (x : ℝ) (a : x=1/8) :
    1-2*(x/2)=7/8 := by linarith

end Static477

#print axioms Static477.opposite
#print axioms Static477.reverse
#print axioms Static477.dispersion
#print axioms Static477.equal_modes
#print axioms Static477.pair_product
#print axioms Static477.trace_product
#print axioms Static477.double_angle
#print axioms Static477.mixed_angle
#print axioms Static477.pointer_sign
#print axioms Static477.joint_lower
#print axioms Static477.copy_twice
#print axioms Static477.single_unknown
#print axioms Static477.joint_unknown
#print axioms Static477.single_leak
