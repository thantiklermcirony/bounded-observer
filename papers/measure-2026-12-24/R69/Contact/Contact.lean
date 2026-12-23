import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Basic.Real.Basic

namespace BoundedContact

theorem relativeRate (f g a : ℝ) (hf : 0<f) (hg : 0<g) (ha : 0<a)
    (hs : 4*f^2-g^2=3) :
    (5*(a/f-2*a/g))/((1/f+1/g)/a) = -15*a^2/((2*f+g)*(f+g)) := by
  field_simp
  linear_combination -5*(f+g)*hs

theorem orbitAcceleration (H dH v dv l : ℝ) (hv : 0<v) (h : dv = -l*v*H) :
    ((dH*v-H*dv)/v^2)/v=(dH+l*H^2)/v^2 := by
  rw [h]
  field_simp
  ring

theorem source (z V dV E dE H K : ℝ) (hv : 0<V) (h : dE = -H*K)
    (hV : dV=z*V) :
    (dE*V-E*dV)/V^2= -z*(E/V)-H*(K/V) := by
  rw [h,hV]
  field_simp
  ring

theorem phaseChord (x y c : ℝ) (hc : |x-y| ≤ c) :
    |x^2-y^2| ≤ c * |x+y| := by
  rw [sq_sub_sq,abs_mul]
  rw [mul_comm]
  exact mul_le_mul_of_nonneg_right hc (abs_nonneg _)

theorem price (p p0 e a b c d f : ℝ)
    (x : |p-p0|≤e) (y : e≤a+b+c+d+f) :
    p0-(a+b+c+d+f)≤p ∧ p≤p0+(a+b+c+d+f) := by
  rw [abs_le] at x
  constructor <;> linarith

theorem weighted (p p0 : ℝ) (h : |p-p0|≤3213/10000000)
    (q : |p0-526627688/1000000000| ≤ 1/1000000000) :
    52630/100000<p ∧ p<52695/100000 := by
  rw [abs_le] at h q
  constructor <;> linarith

theorem constantContact (p p0 : ℝ) (h : |p-p0|≤10401/10000000)
    (q : |p0-526389314/1000000000| ≤ 1/1000000000) :
    52534/100000<p ∧ p<52743/100000 := by
  rw [abs_le] at h q
  constructor <;> linarith

end BoundedContact

#print axioms BoundedContact.relativeRate
#print axioms BoundedContact.orbitAcceleration
#print axioms BoundedContact.source
#print axioms BoundedContact.phaseChord
#print axioms BoundedContact.price
#print axioms BoundedContact.weighted
#print axioms BoundedContact.constantContact
