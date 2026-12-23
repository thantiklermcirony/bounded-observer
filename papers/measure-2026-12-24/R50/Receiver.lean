import Mathlib

/-!
R50. Pointwise algebra for the matched gravitating solution and the field receiver.
The action, PDE, Gaussian states, causal support and tail estimates are in the text.
-/
namespace R50
noncomputable section

theorem speed_obstruction (v g : ℝ) (hg : g ≠ 0) :
    (1 - v^2)*(1 - 1) - g^2 * 1 < 0 := by
  have := sq_pos_of_ne_zero hg
  linarith

/-- Work in H₀ units, with the wave velocity and conformal rate as inputs. -/
theorem clock_work (b N w v t : ℝ) (hb : b ≠ 0) (hN : N ≠ 0) :
    N * (-3*w*v*t/(N*b)) + (3*w/b)*v*t = 0 := by
  field_simp
  ring

theorem wave_work (a v dv b db w t : ℝ) (hb : b ≠ 0)
    (he : b^2*dv + 2*b*db*v + b^2*a = t) :
    3*w/2*(db*(v^2+a^2)+b*(2*v*dv+2*a*v)) +
      3*w/2*db*(3*v^2-a^2) = 3*w/b*v*t := by
  rw [← he]
  field_simp
  ring

theorem damped_norm (a v dv b db t : ℝ) (hb : 0 < b) (hd : 0 ≤ db)
    (he : b^2*dv + 2*b*db*v + b^2*a = t) :
    b^2*(a*v+v*dv) ≤ v*t := by
  rw [← he]
  nlinarith [show 0 ≤ 2*b*db*v^2 by positivity]

theorem expansion_bound (b w ρ2 u : ℝ)
    (hb : 1 ≤ b) (hw : 0 ≤ w) (hw' : w ≤ 32)
    (hr : ρ2 ≤ 25 * 10^6) (hc : u ≤ 1920000) :
    u/(6*b^3) + w*ρ2/(4*b^2) ≤ (10:ℝ)^10 := by
  have bh : 1 ≤ b^2 := one_le_pow₀ hb
  have bh' : 1 ≤ b^3 := one_le_pow₀ hb
  have h : u/(6*b^3) ≤ 320000 := by
    apply (div_le_iff₀ (by linarith)).mpr
    linarith
  have h' : w*ρ2/(4*b^2) ≤ 200000000 := by
    apply (div_le_iff₀ (by linarith)).mpr
    nlinarith
  linarith

/-- Signed estimate valid in either window after division by the launch magnitude. -/
theorem signed_window (b v c e : ℝ) (hb : 1 ≤ b) (hb' : b ≤ 126/100)
    (hc : 66/100 ≤ c) (he : e ≤ 1/1000)
    (hv : c/b - (1-1/b) - e ≤ v) :
    3/10 < v := by
  have h : (131/100:ℝ) < (c+1)/b := by
    apply (lt_div_iff₀ (by linarith)).mpr
    linarith
  rw [add_div] at h
  linarith

theorem ball_signal (u a : ℝ) (hu : 98/100 ≤ u)
    (ha : 2048/(7/4) ≤ a) : 330 < u*(3/10)*a := by
  nlinarith

theorem delivery_slack (r : ℝ) (hr : r ≤ 1/2) :
    26/10 + r + 4/100 < Real.pi := by
  linarith [Real.pi_gt_d2]

/-- At radius 1/2. The general variance scales as (1/(2R))^4. -/
theorem variance_bound (s0 s1 s2 : ℝ) (h0 : 0 ≤ s0)
    (h : s0 ≤ 1392) (h' : s1 ≤ 75136) (h'' : s2 ≤ 6511786) :
    Real.sqrt (s0*s1) + 8*s0 +
    (s0+2*s1/144+s2/20736)/(4*(16/100)^2) ≤ 49000 := by
  have q : Real.sqrt (s0*s1) ≤ 10230 := by
    apply (Real.sqrt_le_iff).mpr
    constructor
    · norm_num
    · nlinarith
  norm_num
  linarith

theorem sign_margin (m e sd : ℝ) (hm : 330 ≤ m) (he : e ≤ 10)
    (hv : sd^2 ≤ 6125/2) :
    57/10 * sd < m-e := by
  nlinarith [sq_nonneg (sd-56)]

theorem local_energy_floor (B C P r t : ℝ) (ht : t ≤ B)
    (hB : B ≤ C*r^4*P^2) :
    t ≤ 2*C*r^4*(P^2/2) := by
  linarith

theorem halving_cost (R w : ℝ) :
    w / 2 * (2048 / (R/2)^2)^2 = 16 * (w / 2 * (2048/R^2)^2) := by
  ring

/-- Damped propagation through the preparation stage preserves an inverse bound. -/
theorem min_stretch (b db x v k : ℝ) (hb : 0 < b) (hd : 0 ≤ db) :
    0 ≤ 4*b^3*db*((k*x)^2+v^2) + b^4 *
      (2*k^2*x*v + 2*v*(-k^2*x-2*db/b*v)) := by
  have eq : 4*b^3*db*((k*x)^2+v^2) + b^4 *
      (2*k^2*x*v + 2*v*(-k^2*x-2*db/b*v)) =
      4*b^3*db*(k*x)^2 := by
    field_simp
    ring
  rw [eq]
  positivity

#print axioms speed_obstruction
#print axioms clock_work
#print axioms wave_work
#print axioms damped_norm
#print axioms expansion_bound
#print axioms signed_window
#print axioms ball_signal
#print axioms delivery_slack
#print axioms variance_bound
#print axioms sign_margin
#print axioms local_energy_floor
#print axioms halving_cost
#print axioms min_stretch
end
end R50
