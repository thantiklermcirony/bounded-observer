import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Basic.Real.Basic

namespace ReadNoise

theorem fluxNormalization (t n I c : ℝ) (h : c^2 * (2*I*n*t)=1) :
    I*t*c^2*(2*n)=1 := by
  linear_combination h

theorem displacement (n f : ℝ) (hn : 0<n) :
    2*((-1/2)*f+n*(f/(2*n)))=0 := by
  field_simp
  ring

theorem rotorCancels (q p : ℝ) :
    q*(1-1)+p*(0-0)=0 := by ring

theorem canonicalSquare (p z w g : ℝ) (hz : z^2=1) :
    (p+g*z*w)^2=p^2+2*p*g*z*w+g^2*w^2 := by
  linear_combination g^2*w^2 * hz

theorem oscillatorCap (n : ℝ) (h : 1≤n) :
    2*n^2+1/4 ≤ (3*n/2)^2 := by nlinarith

theorem filterCap (n a : ℝ) (h : 1≤n)
    (ha : n^2*a ≤ 27*(3*n/2)+3/4) :
    n*a≤165/4 := by
  have hn : 0<n := by linarith
  apply le_of_mul_le_mul_left _ hn
  nlinarith

theorem varianceCap (K I π S : ℝ) (hi : 0<I) (hp : 0<π)
    (h : S≤5/4) :
    K^2*S/(2*π*I) ≤ K^2*5/(8*π*I) := by
  field_simp
  nlinarith [mul_le_mul_of_nonneg_left h (sq_nonneg K)]

theorem gaussianError (V gain : ℝ) (h : 1-V/32 ≤ gain) :
    (1-gain)/2≤V/64 := by linarith

theorem twoSigns (g : ℝ) : (1+(-g))/2=(1-g)/2 := by ring

theorem cauchyPair (x y a b : ℝ) :
    (x*a-y*b)^2 + (x*b+y*a)^2=(x^2+y^2)*(a^2+b^2) := by ring

theorem floor (N V π : ℝ) (hN : 0<N) (h : (2*π)^2≤4*V*N) :
    π^2/(32*N) ≤ V/32 := by
  field_simp
  linarith

theorem squareLeak (r : ℝ) :
    (1-r^2)=4*((1-r)/2)*(1-(1-r)/2) := by ring

end ReadNoise

#print axioms ReadNoise.fluxNormalization
#print axioms ReadNoise.displacement
#print axioms ReadNoise.rotorCancels
#print axioms ReadNoise.canonicalSquare
#print axioms ReadNoise.oscillatorCap
#print axioms ReadNoise.filterCap
#print axioms ReadNoise.varianceCap
#print axioms ReadNoise.gaussianError
#print axioms ReadNoise.twoSigns
#print axioms ReadNoise.cauchyPair
#print axioms ReadNoise.floor
#print axioms ReadNoise.squareLeak
