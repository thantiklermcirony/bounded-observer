import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Analysis.InnerProductSpace.Basic

/-! Exact projected amplitudes. The commuting ring coefficients can be
taken one coordinate of the outgoing carrier at a time. The signed patterns
are expanded in the two opposite and two equal-sign Bell pairs. -/
namespace Pointer476

section
variable {R : Type*} [CommRing R]

structure Pair (R : Type*) where
  pos : R
  neg : R
  same : R
  other : R

abbrev Board (R : Type*) := Bool → Bool → Pair R

def gate (u v q : R) (a b : Pair R) : Pair R :=
  ⟨u*a.pos-v*b.same, q*a.neg, u*a.same-v*b.pos, q*a.other⟩

def first (u v q : R) (x : Board R) : Board R :=
  fun i j => gate u v q (x i j) (x (!i) j)

def second (u v q : R) (x : Board R) : Board R :=
  fun i j => gate u v q (x i j) (x i (!j))

def both (u v q : R) (x : Board R) := second u v q (first u v q x)

def writePair (a d b e : R) (w : Pair R) : Pair R :=
  ⟨a*w.pos+d*w.neg, d*w.pos+a*w.neg, b*w.same+e*w.other, e*w.same+b*w.other⟩

def ready (i j : Bool) : Pair R :=
  if i || j then ⟨0,0,0,0⟩ else ⟨1,1,0,0⟩

def finalBoard (u v q a d b e : R) : Board R :=
  both u v q (fun i j => writePair a d b e (both u v q ready i j))

def recover (w : Pair R) := w.pos+w.neg

theorem ideal_copy (x : Board R) (i j : Bool) :
    both 0 1 1 x i j =
      ⟨(x (!i) (!j)).pos, (x i j).neg, (x (!i) (!j)).same, (x i j).other⟩ := by
  simp [both,second,first,gate]

theorem gates_commute (u v q : R) (x : Board R) :
    first u v q (second u v q x) = second u v q (first u v q x) := by
  funext i j
  simp [second,first,gate]
  constructor <;> ring

theorem plus_path (u v q a d b e : R) :
    recover (finalBoard u v q a d b e false false) =
      (q^4+u^4+v^4)*a + 2*(u*q)^2*d + 2*(u*v)^2*b := by
  simp [recover,finalBoard,both,second,first,gate,ready,writePair]
  ring

theorem minus_path (u v q a d b e : R) :
    recover (finalBoard u v q a d b e true true) =
      2*(q*v)^2*d + 2*(u*v)^2*(a+b) := by
  simp [recover,finalBoard,both,second,first,gate,ready,writePair]
  ring

theorem ideal_plus (a d b e : R) :
    recover (finalBoard 0 1 1 a d b e false false) = 2*a := by
  rw [plus_path]
  ring

theorem ideal_minus (a d b e : R) :
    recover (finalBoard 0 1 1 a d b e true true) = 2*d := by
  rw [minus_path]
  ring

theorem nophase (p q : R) :
    (p+q)+(q-p)=2*q ∧ (p+q)-(q-p)=2*p := by constructor <;> ring

theorem two_pass (x y : R) :
    (1-x*y)^2 + (x+y)^2 = (1+x^2)*(1+y^2) := by ring

theorem output_zero (x y : R) (h : 1-x*y+x+y=0) :
    (1-x*y)*1+(x+y)*1 = 0 ∧ (1-x*y)*(-1)-(x+y) = 0 := by
  constructor
  · linear_combination h
  · linear_combination -h

theorem fold_sign (m : R) (a b : R) :
    (a+b*m)^2 - (a-b*m)^2 = 4*a*b*m := by ring

end

theorem first_difference :
    (10041:ℚ)/16384 - 9529/16384 = 1/32 := by norm_num

theorem contraction {E : Type*} [SeminormedAddCommGroup E] (a b c : E) :
    ‖a‖ - ‖b‖ - ‖c‖ ≤ ‖a+b+c‖ := by
  have h := norm_sub_le (a+b+c) c
  have g := norm_sub_le (a+b) b
  rw [add_sub_cancel_right] at h g
  linarith

theorem ideal_cycle (a b c x : Bool) :
    (if (x == a && x == b && x == c) || (x != a && x != b && x != c)
      then true else false) = (a == b && a == c) := by
  cases a <;> cases b <;> cases c <;> cases x <;> decide

end Pointer476

#print axioms Pointer476.ideal_copy
#print axioms Pointer476.gates_commute
#print axioms Pointer476.plus_path
#print axioms Pointer476.minus_path
#print axioms Pointer476.ideal_plus
#print axioms Pointer476.ideal_minus
#print axioms Pointer476.nophase
#print axioms Pointer476.two_pass
#print axioms Pointer476.output_zero
#print axioms Pointer476.fold_sign
#print axioms Pointer476.first_difference
#print axioms Pointer476.contraction
#print axioms Pointer476.ideal_cycle
