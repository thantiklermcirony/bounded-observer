import Mathlib

/-! R55. Free load conservation, coherent error bounds and transfer of a
reference estimate to a perturbed state. The operator dynamics are in Recorder.md. -/
namespace Load
noncomputable section
open MeasureTheory Set

-- p and u denote squared physical momenta, x and y positive energies.
theorem continuity {x y p u m : ℝ} (hp : x^2=m^2+p) (hu : y^2=m^2+u) :
    (x-y)*((x+y)/2)=(p-u)/2 := by nlinarith

theorem momentum {δ e kJ J : ℝ} (he : 0<e) (h : kJ=δ*e) :
    kJ * J/e=δ*J := by rw [h]; field_simp

theorem trace_correction {x y p q : ℝ} (hx : 0<x) (hy : 0<y) :
    (p^2/x+q^2/y)/2-((p+q)/2)^2/((x+y)/2) =
      (p*y-q*x)^2/(2*x*y*(x+y)) := by
  have h : 0<x+y := by positivity
  field_simp
  ring

theorem current_norm {p q x y : ℝ} (hx : 0<x) (hy : 0<y)
    (hp : |p|≤x) (hq : |q|≤y) :
    ((p+q)/2)^2/((x+y)/2) ≤ (x+y)/2 := by
  have h : 0<(x+y)/2 := by positivity
  rw [div_le_iff₀ h, ← sq]
  have a := abs_add_le p q
  have b : |(p+q)/2| ≤ (x+y)/2 := by
    rw [abs_div, abs_of_pos (by norm_num : (0:ℝ)<2)]
    linarith
  simpa only [sq_abs] using (sq_le_sq₀ (abs_nonneg _) h.le).mpr b

-- Split a nonnegative spectral sum into low and high parts.
theorem spectral_cap {lo hi mass : ℝ} (hl : lo ≤ 9000)
    (hm : mass ≤ 49000000) (hh : hi*4681 ≤ mass) :
    lo+hi < 142^2 := by linarith

-- The field estimate is applied branchwise on the reference trajectory.
theorem drive_cap {γ r o : ℝ} (hg : γ ≤ 7000) (hr : 0 ≤ r)
    (hr' : r ≤ 1/10^12) (ho : o ≤ 5*142*(1+2*γ)*r) :
    o ≤ 994071/10^11 := by
  have := mul_le_mul_of_nonneg_right hg hr
  linarith

theorem add_costs {d b c u v w t : ℝ}
    (hd : d ≤ 994071/10^11) (hb : b ≤ 1/10^15)
    (hc : c ≤ 26/10^10) (hu : u ≤ 1/10^25) (hv : v ≤ 2/10^12)
    (hw : w ≤ 1/10^25) (ht : t ≤ 2/10^11) :
    d+b+c+u+v+w+t ≤ 101/10^7 := by linarith

variable {H : Type*} [NormedAddCommGroup H] [NormedSpace ℝ H]
-- The interaction-picture curve y is both evolutions compared at a common
-- final time. Its derivative is the perturbation on the reference state,
-- conjugated by an isometry. This lemma only needs the resulting norm bound.
theorem integrated [CompleteSpace H] {a b : ℝ} (hab : a ≤ b) (y dy : ℝ → H)
    (h : ∀ s ∈ uIcc a b, HasDerivAt y (dy s) s)
    (hi : IntervalIntegrable dy volume a b) :
    ‖y b - y a‖ ≤ ∫ s in a..b, ‖dy s‖ := by
  rw [← intervalIntegral.integral_eq_sub_of_hasDerivAt h hi]
  exact intervalIntegral.norm_integral_le_integral_norm hab

theorem failure_amplitude (actual ref : H) (P : H →ₗ[ℝ] H)
    (hp : ∀ x, ‖P x‖ ≤ ‖x‖)
    (hr : ‖P ref‖^2 ≤ 475/10^6) (hd : ‖actual-ref‖ ≤ 101/10^7) :
    999524/10^6 < (1:ℝ) - ‖P actual‖^2 := by
  have h : ‖P ref‖ ≤ 218/10000 := by
    nlinarith only [hr, norm_nonneg (P ref)]
  have g : ‖P actual‖ ≤ 218/10000 + 101/10^7 := by
    have t := hp (actual-ref)
    rw [map_sub] at t
    have m := norm_sub_norm_le (P actual) (P ref)
    linarith only [h,t,m,hd]
  nlinarith only [g, norm_nonneg (P actual)]

theorem dilution {x y c : ℝ} (hx : 0<x) (hc : 0<c) :
    c*y/(c*x)=y/x := by field_simp

theorem stored [CompleteSpace H] {a b : ℝ} (hab : a ≤ b) (y dy : ℝ → H)
    (h : ∀ s ∈ uIcc a b, HasDerivAt y (dy s) s)
    (hi : IntervalIntegrable dy volume a b)
    (P : H →ₗ[ℝ] H) (hp : ∀ x, ‖P x‖ ≤ ‖x‖)
    (hr : ‖P (y a)‖^2 ≤ 475/10^6)
    {γ r d l c u v w t : ℝ}
    (hg : γ ≤ 7000) (h₀ : 0 ≤ r) (h₁ : r ≤ 1/10^12)
    (hd : d ≤ 5*142*(1+2*γ)*r) (hl : l ≤ 1/10^15)
    (hc : c ≤ 26/10^10) (hu : u ≤ 1/10^25) (hv : v ≤ 2/10^12)
    (hw : w ≤ 1/10^25) (ht : t ≤ 2/10^11)
    (hs : (∫ s in a..b, ‖dy s‖) ≤ d+l+c+u+v+w+t) :
    999524/10^6 < (1:ℝ) - ‖P (y b)‖^2 := by
  apply failure_amplitude (y b) (y a) P hp hr
  exact (integrated hab y dy h hi).trans
    (hs.trans (add_costs (drive_cap hg h₀ h₁ hd) hl hc hu hv hw ht))

#print axioms continuity
#print axioms momentum
#print axioms trace_correction
#print axioms current_norm
#print axioms spectral_cap
#print axioms drive_cap
#print axioms add_costs
#print axioms integrated
#print axioms failure_amplitude
#print axioms dilution
#print axioms stored
end
end Load
