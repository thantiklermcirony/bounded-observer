import Mathlib

/- Scalar identities used after reducing the constraints on paper. -/
namespace TiltedLaunch

theorem normalProjection (a u t : ℝ) :
    a * (1 / 2 - 3 / 2 * (1-u)) + (1-u)*t =
    -(1 - 3 / 2 * u)*a + (1-u)*t := by ring

theorem extremePair (a u t : ℝ) :
    t - (a * (1 / 2 - 3 / 2 * (1-u)) + (1-u)*t) - u*t =
    (1 - 3 / 2 * u)*a := by ring

theorem firstImage (u : ℝ) :
    (3/4:ℝ)/(2*(9/8))*(-3/2)*u/2 = -u/4 := by ring

theorem traceBound (u t : ℝ) (ht : u^2/8 ≤ t) :
    1/19 ≤ t + (1-3*u/2)^2 := by
  linarith only [ht, sq_nonneg (19*u-12)]

theorem tiltedPower (u : ℝ) :
    (1-3*u/2)^2 + 4*(1-u)*u = 1 + u - 7/4*u^2 := by ring

theorem allDirections (u : ℝ) (hu : 0 ≤ u) (hv : u ≤ 1) :
    1/4 ≤ (1-3*u/2)^2 + 4*(1-u)*u := by
  rw [tiltedPower]
  nlinarith [mul_nonneg hu (sub_nonneg.mpr hv)]

theorem hiddenPrincipal : (1:ℝ) - 3*(2/3)/2 = 0 := by norm_num

theorem noBlindAngle (a b u : ℝ)
    (ha : (18/1000000:ℝ)^2 ≤ a^2)
    (hb : (4315/1000000:ℝ)^2 ≤ b^2) :
    (179/10000000:ℝ)^2 < (a*(1-3*u/2))^2 + (b*u)^2/2 := by
  have h1 := mul_le_mul_of_nonneg_right ha (sq_nonneg (1 - 3*u/2))
  have h2 := mul_le_mul_of_nonneg_right hb (sq_nonneg u)
  linarith only [h1,h2,sq_nonneg (18620683*u-972)]

theorem gaugeTrace (theta density a b t : ℝ) (hb : b ≠ 0) :
    theta + a*t - a*((density+b*t)/b) = theta - a*(density/b) := by
  field_simp
  ring

theorem harmonicTail (r x y : ℝ)
    (h : x ≤ y + r) (hs : 3*r ≤ x) : x ≤ 3*y/2 := by linarith

theorem shell3 (k : ℕ) (hk : 0 < k) :
    (2*k+1)^3 - (2*k-1)^3 = 24*k^2 + 2 := by
  obtain ⟨m, hm⟩ := Nat.exists_eq_succ_of_ne_zero (Nat.ne_of_gt hk)
  subst k
  rw [Nat.sub_eq_iff_eq_add]
  · rw [show 2 * m.succ - 1 = 2 * m + 1 by omega, Nat.succ_eq_add_one m]
    ring
  · exact Nat.pow_le_pow_left (by omega) _

end TiltedLaunch

#print axioms TiltedLaunch.normalProjection
#print axioms TiltedLaunch.extremePair
#print axioms TiltedLaunch.firstImage
#print axioms TiltedLaunch.traceBound
#print axioms TiltedLaunch.tiltedPower
#print axioms TiltedLaunch.allDirections
#print axioms TiltedLaunch.hiddenPrincipal
#print axioms TiltedLaunch.noBlindAngle
#print axioms TiltedLaunch.gaugeTrace
#print axioms TiltedLaunch.harmonicTail
#print axioms TiltedLaunch.shell3
