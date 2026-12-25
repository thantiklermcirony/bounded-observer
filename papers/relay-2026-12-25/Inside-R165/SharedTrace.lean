import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.Ring

namespace SharedTrace

theorem readTagged {x y t : ℝ} (tag : t ≠ 0)
    (old : x^2=y^2) (fresh : (x+t)^2=(y+t)^2) : x=y := by
  have h : t*(x-y)=0 := by nlinarith
  exact sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_left tag)

theorem link {x y u v : ℝ} (nz : u ≠ 0)
    (known : u=v) (original : u*x=v*y) : x=y :=
  mul_left_cancel₀ nz (by rw [original,known])

theorem cancelSafe {x y u v t : ℝ} (tag : t ≠ 0)
    (old : u^2=v^2) (fresh : (u+t)^2=(v+t)^2)
    (first : u*x=v*y) (second : (u+t)*x=(v+t)*y) : x=y := by
  have known := readTagged tag old fresh
  by_cases h : u=0
  · have h' : u+t ≠ 0 := by rwa [h,zero_add]
    exact link h' (by rw [known]) second
  · exact link h known first

theorem twoProducts {x y t : ℝ} (tag : t ≠ 0) :
    ((x+t)*y-x*y)/t=y := by
  rw [div_eq_iff tag]
  ring

theorem transport {a b x y w : ℝ} (nz : w ≠ 0)
    (h : a*w*x=b*w*y) : a*x=b*y := by
  apply mul_left_cancel₀ nz
  calc
    _ = a*w*x := by ring
    _ = b*w*y := h
    _ = _ := by ring

theorem ambiguity {a b x y : ℝ} (nz : a ≠ 0) (sq : a^2=b^2)
    (pair : a*x=b*y) : (b=a ∧ y=x) ∨ (b= -a ∧ y= -x) := by
  have h : (b-a)*(b+a)=0 := by nlinarith
  rcases mul_eq_zero.mp h with e|e
  · have t := sub_eq_zero.mp e
    left
    exact ⟨t,(link nz t.symm pair).symm⟩
  · have t : b= -a := by linarith
    right
    refine ⟨t,?_⟩
    apply mul_left_cancel₀ nz
    rw [t] at pair
    nlinarith

section Operators
variable {R : Type*} [Ring R]
def ad (x y : R) : R := x*y-y*x

theorem bracket (x y z : R) :
    ad x (ad y z) - ad y (ad x z) = ad (ad x y) z := by
  unfold ad
  noncomm_ring

theorem entry (x y : R) (anti : x*y= -(y*x)) :
    ad x y=x*y+x*y := by
  unfold ad
  rw [show y*x= -(x*y) by rw [anti,neg_neg],sub_neg_eq_add]

theorem select (a b x y : R) (zero : a*b=0) :
    x*a*b*y=0 := by rw [mul_assoc x a b,zero,mul_zero,zero_mul]

end Operators

end SharedTrace
#print axioms SharedTrace.readTagged
#print axioms SharedTrace.link
#print axioms SharedTrace.cancelSafe
#print axioms SharedTrace.twoProducts
#print axioms SharedTrace.transport
#print axioms SharedTrace.ambiguity
#print axioms SharedTrace.bracket
#print axioms SharedTrace.entry
#print axioms SharedTrace.select
