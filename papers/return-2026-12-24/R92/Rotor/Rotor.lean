import Mathlib

namespace Inside92.Rotor

theorem momentBound (s t : ℂ) (ε : ℝ) (hs : 1-ε ≤ ‖s‖^2) (ht : 1-ε ≤ ‖t‖^2) :
    1-ε ≤ ‖s*t‖ := by
  rw [norm_mul]
  rcases le_total ‖s‖ ‖t‖ with h|h
  · nlinarith [norm_nonneg s]
  · nlinarith [norm_nonneg t]

theorem visibility (z p q a : ℂ) (ε δ : ℝ) (ha : ‖a‖ = 1)
    (hp : ‖p-z‖ ≤ ε) (hq : ‖q-z‖ ≤ ε)
    (hv : 1-ε ≤ ‖z‖) (hcom : ‖p-a*q‖ ≤ δ) :
    ‖1-a‖ * (1-ε) ≤ 2*ε + δ := by
  calc
    _ ≤ ‖1-a‖*‖z‖ := mul_le_mul_of_nonneg_left hv (norm_nonneg _)
    _ = ‖(z-p)+(p-a*q)+a*(q-z)‖ := by rw [← norm_mul]; congr 1; ring
    _ ≤ ‖z-p‖+‖p-a*q‖+‖a*(q-z)‖ := by
      exact le_trans (norm_add_le _ _) (add_le_add_left (norm_add_le _ _) _)
    _ ≤ _ := by rw [norm_sub_rev z p, norm_mul, ha]; linarith

theorem actionCost (ε q E D : ℝ) (he : 0 < ε) (hD : 0 < D)
    (h : q^2*(1-ε) ≤ 4*E*ε) :
    q^2*(1-ε)/(8*ε*D^2) ≤ E/(2*D^2) := by
  rw [div_le_div_iff₀ (by positivity) (by positivity)]
  nlinarith only [mul_le_mul_of_nonneg_right h (sq_nonneg D)]

theorem curvature (x c : ℝ) (hc : c^2 ≤ 1/4) :
    13/16 ≤ 1+6*c*x+12*x^2 := by
  nlinarith [sq_nonneg (4*x+c)]

theorem reciprocal (K b h : ℝ) (hk : 0 < K) (hb : 0 < b) (hh : 0 < h) :
    ((b*h+h^2/(2*K)) + (-b*h+h^2/(2*K))) / (b*h^2) = 1/(K*b) := by
  field_simp
  ring

end Inside92.Rotor
open Inside92.Rotor
#print axioms momentBound
#print axioms visibility
#print axioms actionCost
#print axioms curvature
#print axioms reciprocal
