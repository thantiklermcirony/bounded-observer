import WindowRead
noncomputable section
open Matrix Real VisibleGap TwoSlopes WindowRead WordClock LocalEcho
namespace OutsideWrite

variable {n : ℕ} {p H : Fin n → ℝ} {c d h : ℝ} {Y : Mat n}

theorem staticPair (law : ∀ i, H i = d - c * log (p i)) (Y : Mat n) :
    ratio p Y = log (LocalEcho.start p H Y 0).re - log (LocalEcho.back p H Y 0).re := by
  rw [(static law Y).1,(static law Y).2,ratio]

theorem zeroPredicts (hp : ∀ i, 0 < p i) (hc : 0 < c)
    (law : ∀ i, H i = d - c * log (p i)) (y : Y ≠ 0) (v : 0 < h) (r : safe H h)
    (m : score p H Y h = 0) (t : ℝ) :
    evolve H t Y = Complex.exp (↑(c*(log (LocalEcho.start p H Y 0).re -
      log (LocalEcho.back p H Y 0).re)*t) * Complex.I) • Y := by
  rw [← staticPair law Y]
  exact predicts law ((WindowRead.check hp hc law y v r).2.mp m) t

/-- If two preparations already agree on the tested operation, a later
    difference requires a strictly positive short-lag score. -/
theorem writes (hp : ∀ i, 0 < p i) (hc : 0 < c)
    (law : ∀ i, H i = d - c * log (p i)) (y : Y ≠ 0) (v : 0 < h) (r : safe H h)
    (a b : Mat n →ₗ[ℂ] ℂ) (same : a Y = b Y)
    (message : ∃ t, a (evolve H t Y) ≠ b (evolve H t Y)) :
    0 < score p H Y h := by
  obtain ⟨t,u⟩ := message
  exact (WindowRead.check hp hc law y v r).1.lt_of_ne (fun z => u (by
    rw [zeroPredicts hp hc law y v r z.symm t,map_smul,map_smul,same]))

theorem bounded (hp : ∀ i, 0 < p i) (hc : 0 < c)
    (law : ∀ i, H i = d - c * log (p i)) (y : Y ≠ 0) (v : 0 < h) (r : safe H h)
    (t : ℝ) :
    error (F p Y) (Z p) (ratio p Y) (c*t) +
    error (R p Y) (-Z p) (-ratio p Y) (c*t) ≤
      PhaseBudget.factor (c*t) * (π*score p H Y h / (2*h*c)) := by
  have k := (interval hp hc law y v r).1
  have j := (VisibleGap.test hp y hc).2.2 t
  apply j.trans
  apply mul_le_mul_of_nonneg_left _ (by unfold PhaseBudget.factor; positivity)
  rw [div_le_div_iff₀ hc (by positivity)]
  rw [div_mul_eq_mul_div,div_le_iff₀ Real.pi_pos] at k
  exact (show _ ≤ _ from by nlinarith [mul_le_mul_of_nonneg_right k hc.le])

theorem fixed (hp : ∀ i, 0 < p i) (hc : 0 < c)
    (law : ∀ i, H i = d - c * log (p i)) (y : Y ≠ 0) (v : 0 < h) (r : safe H h)
    (herm : Yᴴ = Y) :
    score p H Y h = 0 ↔ ∀ t, evolve H t Y = Y := by
  have e (t : ℝ) : LocalEcho.start p H Y t = LocalEcho.back p H Y t := by
    rw [LocalEcho.start,LocalEcho.back,herm]
  constructor
  · intro z t
    rw [zeroPredicts hp hc law y v r z t,e,sub_self]
    simp
  · intro m
    have a : LocalEcho.start p H Y h = LocalEcho.start p H Y 0 := by
      unfold LocalEcho.start
      rw [m,m]
    have im : (LocalEcho.start p H Y 0).im = 0 := by
      simp [first law,Complex.im_sum]
    rw [score,← e,← e,a,Complex.mul_im,im]
    simp

end OutsideWrite

#print axioms OutsideWrite.staticPair
#print axioms OutsideWrite.zeroPredicts
#print axioms OutsideWrite.writes
#print axioms OutsideWrite.bounded
#print axioms OutsideWrite.fixed
