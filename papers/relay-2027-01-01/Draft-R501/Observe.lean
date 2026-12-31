import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum


import Mathlib.Tactic.NoncommRing
import Mathlib.Algebra.Module.Defs

namespace Observe501

theorem discard {R : Type} [Ring R] (A B : R) (ha : A*A=1) (hb : B*B=1) :
    (A*B+B*A)*(A*B+B*A) = A*(A+B*A*B)+(A+B*A*B)*A := by
  calc
    _ = A*B*A*B + A*(B*B)*A + B*(A*A)*B + B*A*B*A := by noncomm_ring
    _ = _ := by rw [ha,hb,mul_one,mul_one,ha,hb]; noncomm_ring; rw [ha, add_comm (2 • (1 : R))]

theorem flip {R : Type} [Ring R] (A B C D : R)
    (ha : D*A = -(A*D)) (hb : D*B = -(B*D))
    (hc : D*C = -(C*D)) (hd : D*D = 1) :
    D*(A*B*C)*D = -(A*B*C) := by
  calc
    _ = D*A*B*C*D := by noncomm_ring
    _ = -(A*(D*B)*C*D) := by rw [ha]; noncomm_ring
    _ = A*B*(D*C)*D := by rw [hb]; noncomm_ring
    _ = -(A*B*C*(D*D)) := by rw [hc]; noncomm_ring
    _ = _ := by rw [hd,mul_one]

theorem obstruction {R : Type} [Ring R] (A B C D : R)
    (ha : D*A = -(A*D)) (hb : D*B = -(B*D))
    (hc : D*C = -(C*D)) (hd : D*D = 1)
    (tr : R → ℝ) (cyc : ∀ x y, tr (x*y)=tr (y*x))
    (neg : ∀ x, tr (-x) = - tr x) : tr (A*B*C) = 0 := by
  have h := cyc (D*(A*B*C)) D
  rw [flip A B C D ha hb hc hd, neg, ← mul_assoc D D, hd, one_mul] at h
  linarith

theorem residual (a b c t : ℝ) (ht : t*(1-a) = a-b) :
    2 + 2*t^2*(1-a) - 2*c - 4*t*(a-b) = 2*(1-c-t*(a-b)) := by
  nlinarith [congrArg (fun x : ℝ => t*x) ht]

theorem saturation {V : Type} [AddCommGroup V] [Module ℝ V]
    (q : V → ℝ) (pos : ∀ x, 0 ≤ q x) (faith : ∀ x, q x = 0 → x = 0)
    (e x y z : V) (t : ℝ)
    (h : q e + q (z - t • y + t • x) + q (y - t • x) + q x = 0) :
    e = 0 ∧ x = 0 ∧ y = 0 ∧ z = 0 := by
  have hp := pos (z - t • y + t • x)
  have hq := pos (y - t • x)
  have hx := faith x (by linarith [pos e, pos x])
  have hy := faith (y - t • x) (by linarith [pos e, pos x])
  have hz := faith (z - t • y + t • x) (by linarith [pos e, pos x])
  simp only [hx, smul_zero, sub_zero] at hy
  simp only [hx, hy, smul_zero, sub_zero, add_zero] at hz
  exact ⟨faith e (by linarith [pos e, pos x]), hx, hy, hz⟩

theorem antipodal (a b t : ℝ) (ht : t*(1+a) = a+b) :
    -b+t*(1+a) = a ∧ -a+t*(1+a) = b ∧
    1-2*t*(a+b)+2*t^2*(1+a) = 1 := by
  refine ⟨by linarith, by linarith, ?_⟩
  nlinarith [congrArg (fun x : ℝ => t*x) ht]

end Observe501

#print axioms Observe501.discard
#print axioms Observe501.flip
#print axioms Observe501.obstruction
#print axioms Observe501.residual
#print axioms Observe501.saturation
#print axioms Observe501.antipodal
