import Mathlib

namespace Three

section
variable {R : Type*} [Ring R]

def twice (a b : R) := a*b+b*a

theorem interrupt (a b : R) (ha : a*a=1) (hb : b*b=1) :
    twice a (a+b*a*b) = (twice a b)^2 := by
  unfold twice
  rw [pow_two]
  calc
    _ = a*b*a*b+b*a*b*a+a*a+a*a := by noncomm_ring
    _ = a*b*a*b+b*a*b*a+a*(b*b)*a+b*(a*a)*b := by
      rw [ha, hb, mul_one, mul_one, ha, hb]
    _ = _ := by noncomm_ring

theorem central (a b : R) (ha : a*a=1) :
    a * twice a b = twice a b * a := by
  unfold twice
  rw [mul_add, add_mul, ← mul_assoc a a, mul_assoc b a, ha, one_mul, mul_one]
  noncomm_ring

theorem compression (a b : R) (ha : a*a=1) :
    (1+a)*b*(1+a) = (1+a)*twice a b := by
  calc
    _ = b+a*b+b*a+a*b*a := by noncomm_ring
    _ = a*(a*b)+a*b+b*a+a*b*a := by rw [← mul_assoc a a, ha, one_mul]
    _ = _ := by unfold twice; noncomm_ring

theorem rotation (a b c : R) :
    a*b*c-c*(a*b) = a*(twice b c) - twice a c*b := by
  unfold twice
  noncomm_ring

end

theorem variance (r g : ℝ) :
    r - 2*g*g + g*g = r - g^2 := by ring

theorem bound (x e h : ℝ)
    (hb : x^2 ≤ h + e*x) : x^2 ≤ 2*h+e^2 := by
  nlinarith [sq_nonneg (x-e)]

theorem opposite (x : ℝ) (h : x^2=1) :
    ((1+x)/2)^2+((1-x)/2)^2 = 1 := by nlinarith

end Three
#print axioms Three.interrupt
#print axioms Three.central
#print axioms Three.compression
#print axioms Three.rotation
#print axioms Three.variance
#print axioms Three.bound
#print axioms Three.opposite
