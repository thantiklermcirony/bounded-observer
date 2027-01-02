import Mathlib

namespace RoomRatio

theorem translation (gain x y c z : ℂ) (hg : gain ≠ 0) (hc : c ≠ 0) (hz : z ≠ 0) :
    ((gain * x * z) * (gain * y / z)) / (gain * c)^2 = (x*y)/c^2 := by
  field_simp

theorem tilt (a b : ℝ) (h : a ≤ b) (ha : a < 1/3) (hb : b < 1/3) :
    (1-a)/(1-3*a) ≤ (1-b)/(1-3*b) := by
  rw [div_le_div_iff₀ (by linarith) (by linarith)]
  nlinarith

theorem separate (a b d e : ℝ) (he : 0 ≤ e) (hu : e < 1)
    (h : b * d * (1 + e)^2 < a * (1 - e)^2) :
    b * d * (1+e) / (1-e) < a * (1-e) / (1+e) := by
  rw [div_lt_div_iff₀ (by linarith) (by linarith)]
  nlinarith

theorem nearPair :
    (229925447:ℝ)*(2499/2497)*(1+1/1000)^2 < 231045797*(1-1/1000)^2 := by
  norm_num

theorem sharpTolerance :
    (229925447:ℝ)*(1+1215/1000000)^2 < 231045797*(1-1215/1000000)^2 ∧
    (231045849:ℝ)*(1-1216/1000000)^2 < 229925384*(1+1216/1000000)^2 := by
  norm_num

end RoomRatio
#print axioms RoomRatio.translation
#print axioms RoomRatio.tilt
#print axioms RoomRatio.separate
#print axioms RoomRatio.nearPair
#print axioms RoomRatio.sharpTolerance
