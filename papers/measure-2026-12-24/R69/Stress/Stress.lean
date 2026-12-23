import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Basic.Real.Basic

namespace QuantumStress

theorem kineticDifference (m E F : ℝ) (he : 0<E) (hf : 0<F) :
    (E-m^2/E)-(F-m^2/F)=(E-F)*(1+m^2/(E*F)) := by
  field_simp
  ring

theorem kineticBound (m E F : ℝ) (hm : 0<m) (he : m≤E) (hf : m≤F) :
    |(E-m^2/E)-(F-m^2/F)| ≤ 2*|E-F| := by
  have ep : 0<E := lt_of_lt_of_le hm he
  have fp : 0<F := lt_of_lt_of_le hm hf
  have hp := mul_pos ep fp
  have h : m^2/(E*F) ≤ 1 := by
    apply (div_le_one hp).mpr
    rw [sq]
    exact mul_le_mul he hf hm.le ep.le
  have hn : 0≤m^2/(E*F) := div_nonneg (sq_nonneg m) hp.le
  rw [kineticDifference m E F ep fp, abs_mul, abs_of_nonneg (show 0≤1+m^2/(E*F) by linarith)]
  nlinarith [abs_nonneg (E-F)]

theorem sameOrder (u v a b : ℝ) (ha : |a| ≤ 2*|u|) (hb : |b| ≤ 2*|v|)
    (h : 0≤u*v) : |a+b|≤2*|u+v| := by
  have he : |u+v|=|u|+|v| := by
    rcases (mul_nonneg_iff.mp h) with ⟨x,y⟩ | ⟨x,y⟩
    · rw [abs_of_nonneg (add_nonneg x y), abs_of_nonneg x, abs_of_nonneg y]
    · rw [abs_of_nonpos (add_nonpos x y), abs_of_nonpos x, abs_of_nonpos y]
      ring
  rw [he]
  linarith [abs_add_le a b]

theorem stressResidual (x y z : ℝ) (hx : |x-y|≤2*|z|) (hy : |y|≤2)
    (w : ℝ) (hz : |z-w|≤5) : |x|≤2*|w|+12 := by
  have h1 : |x| ≤ |x-y|+|y| := by
    have h := abs_add_le (x-y) y
    rw [sub_add_cancel] at h
    exact h
  have h2 : |z| ≤ |z-w|+|w| := by
    have h := abs_add_le (z-w) w
    rw [sub_add_cancel] at h
    exact h
  linarith

theorem conservation (A B N V H K : ℝ) (hv : 0<V) :
    N*(-A*K)/V - (N*H/V^2)*((A+2*B)*V) =
    -(A+2*B)*(N*H/V) - A*(N*K/V) := by
  field_simp
  ring

theorem squaredWork (A r dr k C : ℝ) (ha : 0≤A) (hr : 0<r)
    (work : r*dr ≤ A*(r*k)) (bound : k≤2*r+C) : dr≤A*(2*r+C) := by
  have h : dr ≤ A*k := (mul_le_mul_iff_right₀ hr).mp (by linarith)
  exact h.trans (mul_le_mul_of_nonneg_left bound ha)

theorem integratingFactor (A r dr C f : ℝ) (hf : 0≤f) (h : dr≤A*(2*r+C)) :
    (-2*A*f)*(2*r+C) + f*(2*dr) ≤ 0 := by
  nlinarith [mul_le_mul_of_nonneg_left h hf]

theorem initialExpansion (x y e : ℝ) (hx : 8/1000 ≤ x) (hy : 8/1000 ≤ y)
    (h : |3*x^2-3*y^2| ≤ e/16384) : |x-y|≤125/98304*e := by
  have fact : 3*x^2-3*y^2=3*(x+y)*(x-y) := by ring
  rw [fact,abs_mul,abs_of_nonneg (show 0≤3*(x+y) by linarith)] at h
  have hh : (48/1000:ℝ) ≤ 3*(x+y) := by linarith
  linarith [mul_le_mul_of_nonneg_right hh (abs_nonneg (x-y))]

theorem comparison (x e : ℝ) (he : 0≤e)
    (bound : x ≤ 125/98304*e + 6/100*x + (e+10*x)/16384) :
    x ≤ 15/10000*e := by linarith

theorem crossing (s t gain : ℝ) (h : |s-t| ≤ 3*gain)
    (u v : ℝ) (ha : |u-v| ≤ 2*gain+|s-t|) :
    |10*(u-v)| ≤ 50*gain := by
  rw [abs_mul, abs_of_nonneg (by norm_num : (0:ℝ)≤10)]
  linarith

end QuantumStress

#print axioms QuantumStress.kineticDifference
#print axioms QuantumStress.kineticBound
#print axioms QuantumStress.sameOrder
#print axioms QuantumStress.stressResidual
#print axioms QuantumStress.conservation
#print axioms QuantumStress.squaredWork
#print axioms QuantumStress.integratingFactor
#print axioms QuantumStress.initialExpansion
#print axioms QuantumStress.comparison
#print axioms QuantumStress.crossing
