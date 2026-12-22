import BoundedObserver.Projective
import RescueWindow

namespace Returns
open Real BoundedObserver
noncomputable section

def Y (a b p : ℝ) := a + b * (cos p / sin p)

/-- Recovering to one marker turns a duration into one common transformed signal. -/
theorem observable {x : ℝ → ℝ} {M B s p L : ℝ}
    (hx : ∀ t, HasDerivAt x (M * (B^2 - x t^2)) t)
    (reg : ∀ t, x t + B ≠ 0) (marker : x L ≠ B)
    (sec : x 0 * (s*cos p + B*sin p) = s*(s*sin p - B*cos p))
    (sp : sin p ≠ 0) (size : B^2+s^2 ≠ 0) :
    exp (2*M*B*L) =
      Y ((B+x L)/(B-x L)*((B^2-s^2)/(B^2+s^2)))
        ((B+x L)/(B-x L)*(2*B*s/(B^2+s^2))) p := by
  have r := RescueWindow.rescue_relaxation hx reg L
  rw [neg_mul, exp_neg, ← div_eq_mul_inv] at r
  have X : (x L - B) / (x L + B) ≠ 0 :=
    div_ne_zero (sub_ne_zero.mpr marker) (reg L)
  have out : exp (2*M*B*L) =
      ((x 0 - B) / (x 0 + B)) / ((x L - B) / (x L + B)) := by
    apply (eq_div_iff X).mpr
    rw [mul_comm]
    exact (eq_div_iff (exp_pos _).ne').mp r
  have start : (x 0 - B) / (x 0 + B) =
      -((B^2-s^2)/(B^2+s^2) + (2*B*s/(B^2+s^2))*(cos p/sin p)) := by
    have e0 := reg 0
    field_simp
    linear_combination 2*B*sec
  have reciprocal : ((x L - B) / (x L + B))⁻¹ = -(B+x L)/(B-x L) := by
    rw [inv_div, show x L - B = -(B-x L) by ring, div_neg, neg_div, add_comm]
  rw [out,div_eq_mul_inv _ ((x L-B)/(x L+B)),start,reciprocal]
  unfold Y
  ring

theorem gap (a b x y : ℝ) (hx : sin x ≠ 0) (hy : sin y ≠ 0) :
    Y a b x - Y a b y = b * sin (y - x) / (sin x * sin y) := by
  unfold Y
  rw [sin_sub]
  field_simp
  ring

private theorem ratio {b s t w z x y : ℝ} (r : ℝ) (hb : b ≠ 0)
    (hs : s ≠ 0) (ht : t ≠ 0) (hw : w ≠ 0) (hz : z ≠ 0)
    (hx : x ≠ 0) (hy : y ≠ 0) :
    b*r/(s*w) * (b*r/(t*z)) / (b*y/(s*z) * (b*x/(t*w))) =
    r^2 / (y*x) := by field_simp

theorem clock {a b p h : ℝ} (hb : b ≠ 0)
    (s0 : sin p ≠ 0) (s1 : sin (p+h) ≠ 0)
    (s2 : sin (p+2*h) ≠ 0) (s3 : sin (p+3*h) ≠ 0)
    (u : sin h ≠ 0) (v : sin (3*h) ≠ 0) :
    crossRatio (Y a b p) (Y a b (p+h)) (Y a b (p+2*h)) (Y a b (p+3*h)) =
      sin (2*h)^2 / (sin (3*h) * sin h) := by
  unfold crossRatio
  rw [gap a b _ _ s0 s2, gap a b _ _ s1 s3,
    gap a b _ _ s0 s3, gap a b _ _ s1 s2]
  rw [show p+2*h-p=2*h by ring,show p+3*h-(p+h)=2*h by ring,
    show p+3*h-p=3*h by ring,show p+2*h-(p+h)=h by ring]
  exact ratio (sin (2*h)) hb s0 s1 s2 s3 u v

theorem inverse {h : ℝ} (u : sin h ≠ 0) (v : sin (3*h) ≠ 0) :
    let C := sin (2*h)^2 / (sin (3*h) * sin h)
    4 * (C-1) * cos h^2 = C := by
  dsimp
  have v' : sin (h*3) ≠ 0 := by rwa [mul_comm h]
  field_simp
  rw [mul_comm h 3, sin_two_mul, sin_three_mul]
  linear_combination 16 * sin h ^ 2 * cos h ^ 2 * sin_sq_add_cos_sq h

theorem distance {a b p h : ℝ} (hb : b ≠ 0)
    (s0 : sin p ≠ 0) (s1 : sin (p+h) ≠ 0) (s2 : sin (p+2*h) ≠ 0)
    (u : sin h ≠ 0) (v : sin (2*h) ≠ 0) :
    let q := (Y a b p - Y a b (p+h)) / (Y a b (p+h) - Y a b (p+2*h))
    (q - cos (2*h)) / sin (2*h) = cos p / sin p := by
  dsimp
  rw [gap a b _ _ s0 s1,gap a b _ _ s1 s2,
    show p+h-p=h by ring, show p+2*h-(p+h)=h by ring]
  have r : b*sin h / (sin p * sin (p+h)) / (b*sin h /
      (sin (p+h) * sin (p+2*h))) = sin (p+2*h) / sin p := by field_simp
  rw [r,sin_add]
  field_simp
  ring

theorem locate {a b p h : ℝ} (hb : b ≠ 0) (lo : 0 < p) (hi : p < π)
    (s1 : sin (p+h) ≠ 0) (s2 : sin (p+2*h) ≠ 0)
    (u : sin h ≠ 0) (v : sin (2*h) ≠ 0) :
    let q := (Y a b p - Y a b (p+h)) / (Y a b (p+h) - Y a b (p+2*h))
    p = π/2 - arctan ((q - cos (2*h)) / sin (2*h)) := by
  have id := distance (a := a) hb (sin_pos_of_pos_of_lt_pi lo hi).ne' s1 s2 u v
  dsimp at id ⊢
  rw [id]
  exact RescueWindow.angle_eq_of_mem_Ioo lo hi

#print axioms observable
#print axioms clock
#print axioms inverse
#print axioms locate
end
end Returns
