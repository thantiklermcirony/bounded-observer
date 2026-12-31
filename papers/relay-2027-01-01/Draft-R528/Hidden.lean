import Mathlib.Analysis.SpecialFunctions.Log.Basic

namespace Inside528.Hidden

theorem cost (t r : ℝ) :
    (4+3*r)/2-(4+(1-t)*(3*r)+t*(3*r-r*t))/2 = r*t^2/2 := by
  ring

theorem mass (t : ℝ) (hi : t ≤ 1) :
    min ((1-t)/2) 0 + min (t/2) (t/2) + min 0 ((1-t)/2) = t/2 := by
  rw [min_eq_right (by linarith : 0 ≤ (1-t)/2),min_self,min_eq_left (by linarith : 0 ≤ (1-t)/2)]
  ring

theorem loss (t r e d : ℝ) (he : e=t/2) (hd : d=r*t^2/2) :
    d = 2*r*e^2 := by
  rw [hd,he]
  ring

theorem noSlope (t r e d k : ℝ) (h : 0 < t) (small : r*t < k)
    (he : e=t/2) (hd : d=r*t^2/2) : d < k*e := by
  rw [he,hd]
  nlinarith only [mul_lt_mul_of_pos_right small h]

theorem both (t r e d : ℝ) (he : e=t/4) (hd : d=r*t^2/2) :
    d = 8*r*e^2 := by
  rw [hd,he]
  ring

theorem lowVisibility (r v : ℝ) (h : 3*r*v=4) : v*(r/2)=2/3 := by
  linarith

theorem threeSteps (f x : ℝ) (weight : f=3/6) (mix : x=(1-f)-f) : x=0 := by
  linarith

end Inside528.Hidden

#print axioms Inside528.Hidden.cost
#print axioms Inside528.Hidden.mass
#print axioms Inside528.Hidden.loss
#print axioms Inside528.Hidden.noSlope
#print axioms Inside528.Hidden.both
#print axioms Inside528.Hidden.lowVisibility
#print axioms Inside528.Hidden.threeSteps
