import Mathlib

namespace Readout
open scoped InnerProductSpace

/-- An effect and its complementary effect, written as two measurement arms. -/
theorem overlapBound {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    (r w a b c d : E) (h : ⟪r,w⟫_ℂ = ⟪a,b⟫_ℂ + ⟪c,d⟫_ℂ)
    (ha : ‖a‖ ≤ 1) (hd : ‖d‖ ≤ 1) :
    ‖⟪r,w⟫_ℂ‖ ≤ ‖b‖ + ‖c‖ := by
  rw [h]
  calc
    _ ≤ ‖⟪a,b⟫_ℂ‖ + ‖⟪c,d⟫_ℂ‖ := norm_add_le _ _
    _ ≤ ‖a‖*‖b‖ + ‖c‖*‖d‖ := add_le_add (norm_inner_le_norm _ _) (norm_inner_le_norm _ _)
    _ ≤ 1*‖b‖ + ‖c‖*1 := by gcongr
    _ = _ := by ring

/-- Consequences of the three mode inequalities for a single common POVM. -/
theorem conflict (u v e p q : ℝ)
    (a : 321/1000 ≤ u + p) (b : 337/1000 ≤ v + q)
    (p0 : p ≤ 28/1000) (q0 : q ≤ 28/1000)
    (nonneg : 0 ≤ e) (mass : u^2 + v^2 ≤ e^2)
    (small : e ≤ 25/(615/10)+7/1000) : False := by
  have hu : 293/1000 ≤ u := by linarith
  have hv : 309/1000 ≤ v := by linarith
  have h1 := pow_le_pow_left₀ (by norm_num : (0:ℝ) ≤ 293/1000) hu 2
  have h2 := pow_le_pow_left₀ (by norm_num : (0:ℝ) ≤ 309/1000) hv 2
  have h3 := pow_le_pow_left₀ nonneg small 2
  linarith

theorem evenMode (n y : ℝ) (hn : 1000 ≤ n) (h : n^2*y ≤ 25*n+3000) :
    y ≤ 28/1000 := by
  have npos : 0 < n := by linarith
  apply le_of_mul_le_mul_left _ (pow_pos npos 2)
  nlinarith [mul_nonneg (sub_nonneg.mpr hn) (show 0 ≤ 28*n+3000 by positivity)]

theorem oddMode (n e : ℝ) (hn : 1000 ≤ n)
    (h : (615/10)*n^2*(e-7000/n^2) ≤ 25*n^2) :
    e ≤ 25/(615/10)+7/1000 := by
  have npos : 0 < n := by linarith
  have he : e-7000/n^2 ≤ 25/(615/10) := by
    apply le_of_mul_le_mul_left _ (show 0 < 615/10*n^2 by positivity)
    linarith
  have h' : 7000/n^2 ≤ 7/1000 := by
    rw [div_le_iff₀ (pow_pos npos 2)]
    nlinarith
  linarith

theorem againstAny (n f g : ℝ) (hn : 0 < n)
    (raw : 289 < n*f) (assisted : n*g < 93) : 3*g < f := by
  apply lt_of_mul_lt_mul_left _ hn.le
  linarith

theorem limiting : (820:ℝ) < (615/10)^2 *
    ((32196/100000)^2 + (33795/100000)^2) := by norm_num

end Readout

#print axioms Readout.overlapBound
#print axioms Readout.conflict
#print axioms Readout.evenMode
#print axioms Readout.oddMode
#print axioms Readout.againstAny
#print axioms Readout.limiting
