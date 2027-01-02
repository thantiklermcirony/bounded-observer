import Mathlib

/- Restricted readout algebra, independent of the simulator. -/
namespace Relative
open Complex

theorem decode (x y s : ℂ) (hs : s^2=1) :
    (-I*(I*s*x), I*x, -I*(I*s*y), I*y) =
    (s*x, s*(I*s*x), s*y, s*(I*s*y)) := by
  have a (z : ℂ) : -I*(I*s*z) = s*z := by
    calc
      _ = -(I^2)*s*z := by ring
      _ = _ := by rw [I_sq]; ring
  have b (z : ℂ) : I*z = s*(I*s*z) := by
    calc
      _ = I*z*s^2 := by rw [hs]; ring
      _ = _ := by ring
  rw [a, a, b x, b y]

theorem orthogonal (x y : ℂ) :
    star x*x + star (I*x)*(-I*x) + star y*y + star (I*y)*(-I*y) = 0 := by
  simp only [star_mul, star_def, conj_I]
  linear_combination ((starRingEnd ℂ) x*x + (starRingEnd ℂ) y*y)*I_sq

theorem equal_weights (a b c d : ℂ) (orth : star a*c + star b*d = 0)
    (aa : ‖a‖=‖c‖) (bb : ‖b‖=‖d‖) : ‖a‖=‖b‖ := by
  have h := congrArg (fun t : ℂ => ‖t‖) (eq_neg_of_add_eq_zero_left orth)
  simp only [norm_neg, norm_mul, norm_star, ← aa, ← bb] at h
  nlinarith [norm_nonneg a, norm_nonneg b]

theorem visibility_two (x y : ℝ) (hn : x^2+y^2=1) :
    x*y ≤ 1/2 ∧ (x*y=1/2 ↔ x=y) := by
  constructor
  · nlinarith [sq_nonneg (x-y)]
  · constructor
    · intro he
      have e : (x-y)^2 = 0 := by nlinarith
      exact sub_eq_zero.mp (sq_eq_zero_iff.mp e)
    · intro he
      subst y
      nlinarith

theorem contrast (i j : ℝ) :
    ((i+j)^2-(i-j)^2)/4 = i*j := by ring

end Relative
#print axioms Relative.decode
#print axioms Relative.orthogonal
#print axioms Relative.equal_weights
#print axioms Relative.visibility_two
#print axioms Relative.contrast
