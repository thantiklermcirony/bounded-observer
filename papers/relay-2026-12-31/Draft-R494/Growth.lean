import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace Growth494

theorem increment (x r f v y : ℝ) (hr : r^2=1-x)
    (hf : f^2=x*(1-5/4*x)) (hv : v*f=(1-5/2*x)*r)
    (hy : y=f+r*v) :
    (1-5/4*x)*(1-y^2+v^2)=5/4*x*(1-5/4*x^2) := by
  have h2 : x*(1-5/4*x)*v^2 = (1-5/2*x)^2*(1-x) := by
    rw [← hf, ← hr, ← mul_pow, mul_comm f, hv, mul_pow]
  have h3 : y^2-v^2=x*(1-5/4*x)+2*(1-5/2*x)*(1-x)-x*v^2 := by
    calc
      y^2-v^2 = f^2+2*r*(v*f)+(r^2-1)*v^2 := by rw [hy]; ring
      _ = _ := by rw [hr,hf,hv]; ring_nf; rw [hr]; ring
  nlinarith only [h2,congrArg (fun z : ℝ => (1-5/4*x)*z) h3]

theorem lower (x v y : ℝ) (hx : 0 ≤ x) (small : x ≤ 2/5)
    (law : (1-5/4*x)*(1-y^2+v^2)=5/4*x*(1-5/4*x^2)) :
    v^2+1/5 ≤ y^2 := by
  have h : 0 ≤ (2/5-x)*(2-5/8*x-25/16*x^2) := by
    apply mul_nonneg (sub_nonneg.mpr small)
    nlinarith
  apply le_of_mul_le_mul_left _ (show 0 < 1-5/4*x by linarith)
  nlinarith only [law,h]

theorem upper (x v y : ℝ) (hx : 0 ≤ x) (small : x ≤ 2/5)
    (law : (1-5/4*x)*(1-y^2+v^2)=5/4*x*(1-5/4*x^2)) :
    y^2 ≤ v^2+1 := by
  have h := mul_nonneg hx (show 0 ≤ 1-5/4*x^2 by nlinarith)
  apply le_of_mul_le_mul_left _ (show 0 < 1-5/4*x by linarith)
  nlinarith only [law,h]

theorem energy (x w r f : ℝ)
    (hr : r^2=1-x) (hf : f^2=x*(1-5/4*x)) :
    (w*f)^2+(w*r)^2 ≤ w^2 := by
  rw [mul_pow,mul_pow,hr,hf]
  nlinarith [sq_nonneg (w*x)]

end Growth494

#print axioms Growth494.increment
#print axioms Growth494.lower
#print axioms Growth494.upper
#print axioms Growth494.energy
