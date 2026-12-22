import Mathlib

namespace Readout

theorem twoSamples (a b k : ℝ) (h : k^2 ≤ 4*a*b) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    |k| ≤ a+b := by
  rw [abs_le]
  constructor <;> nlinarith [sq_nonneg (a-b)]

theorem calibration (s l r t b : ℝ) (hl : 0 < l) (hr : 0 < r)
    (noise : b ≤ l^2 * s^2) (pos : 0 ≤ s) (cap : s ≤ r*l*t) :
    b / r^2 ≤ l^4 * t^2 := by
  rw [div_le_iff₀ (by positivity : 0 < r^2)]
  calc
    b ≤ l^2*s^2 := noise
    _ ≤ l^2*(r*l*t)^2 := by gcongr
    _ = l^4*t^2*r^2 := by ring

theorem combine (l t x d e u v h : ℝ) (hd : 0 ≤ d) (he : 0 ≤ e)
    (temporal : u ≤ l^4*t^2) (spatial : v ≤ l^4*x^2)
    (cosmic : d*t^2+3*e*x^2 ≤ h) :
    d*u+3*e*v ≤ h*l^4 := by
  calc
    _ ≤ d*(l^4*t^2)+3*e*(l^4*x^2) := by gcongr
    _ = (d*t^2+3*e*x^2)*l^4 := by ring
    _ ≤ _ := by gcongr

theorem budget (k l l₀ : ℝ) (hk : 0 < k) (hl : 0 ≤ l)
    (claim : k*l₀^4 ≤ k*l^4) : l₀ ≤ l := by
  by_contra! h
  exact (not_lt_of_ge claim) (by gcongr)

theorem interval (s t S T : ℝ) (hs : 0 < s) (ht : 0 < T)
    (left : s ≤ S) (right : T ≤ t) :
    1/t^2-1/s^2 ≤ 1/T^2-1/S^2 := by
  have p : 0 < t := lt_of_lt_of_le ht right
  have q : 0 < S := lt_of_lt_of_le hs left
  gcongr

#print axioms twoSamples
#print axioms calibration
#print axioms combine
#print axioms budget
#print axioms interval
end Readout
