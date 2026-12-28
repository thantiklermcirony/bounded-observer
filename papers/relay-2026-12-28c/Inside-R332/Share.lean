import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

/-!
R332. Algebra of three interacting sites. The equilibrium, curl and
differentiated polynomial equations are hypotheses. These results do
not assert the physical law or differentiate an unknown function.
-/

namespace Share332

/-- Symmetric exchange on three sites gives a sum of squares. -/
theorem dissipation (z₁ z₂ z₃ w₁₂ w₁₃ w₂₃ : ℝ) :
    z₁ * (w₁₂*(z₂-z₁) + w₁₃*(z₃-z₁)) +
    z₂ * (w₁₂*(z₁-z₂) + w₂₃*(z₃-z₂)) +
    z₃ * (w₁₃*(z₁-z₃) + w₂₃*(z₂-z₃)) =
    -(w₁₂*(z₂-z₁)^2 + w₁₃*(z₃-z₁)^2 + w₂₃*(z₃-z₂)^2) := by
  ring

/-- Every harmonic triple for positive symmetric weights is constant. -/
theorem constantTriple (z₁ z₂ z₃ w₁₂ w₁₃ w₂₃ : ℝ)
    (hp : 0 < w₁₂) (hq : 0 < w₁₃) (hr : 0 < w₂₃)
    (h₁ : w₁₂*(z₂-z₁) + w₁₃*(z₃-z₁) = 0)
    (h₂ : w₁₂*(z₁-z₂) + w₂₃*(z₃-z₂) = 0)
    (h₃ : w₁₃*(z₁-z₃) + w₂₃*(z₂-z₃) = 0) :
    z₁ = z₂ ∧ z₂ = z₃ := by
  have h := dissipation z₁ z₂ z₃ w₁₂ w₁₃ w₂₃
  rw [h₁,h₂,h₃] at h
  have hu := mul_nonneg hp.le (sq_nonneg (z₂-z₁))
  have hv := mul_nonneg hq.le (sq_nonneg (z₃-z₁))
  have hw := mul_nonneg hr.le (sq_nonneg (z₃-z₂))
  have h₁₂ : w₁₂*(z₂-z₁)^2 = 0 := by linarith
  have h₂₃ : w₂₃*(z₃-z₂)^2 = 0 := by linarith
  have e := sq_eq_zero_iff.mp ((mul_eq_zero.mp h₁₂).resolve_left hp.ne')
  have f := sq_eq_zero_iff.mp ((mul_eq_zero.mp h₂₃).resolve_left hr.ne')
  exact ⟨(sub_eq_zero.mp e).symm,(sub_eq_zero.mp f).symm⟩

/-- Normalize a common ratio by the sum of three logarithmic derivatives. -/
theorem normalize (x y z U V W : ℝ) (hu : 0 < U) (hv : 0 < V) (hw : 0 < W)
    (hs : x+y+z = 1) (h₁ : x/U = y/V) (h₂ : y/V = z/W) :
    x = U/(U+V+W) ∧ y = V/(U+V+W) ∧ z = W/(U+V+W) := by
  have h : 0 < U+V+W := by positivity
  have hxy := (div_eq_div_iff hu.ne' hv.ne').mp h₁
  have hyz := (div_eq_div_iff hv.ne' hw.ne').mp h₂
  have hxz := (div_eq_div_iff hu.ne' hw.ne').mp (h₁.trans h₂)
  refine ⟨(eq_div_iff h.ne').mpr ?_,(eq_div_iff h.ne').mpr ?_,(eq_div_iff h.ne').mpr ?_⟩
  · linear_combination U*hs + hxy + hxz
  · linear_combination V*hs - hxy + hyz
  · linear_combination W*hs - hxz - hyz

/-- Combining harmonicity and normalization determines all three shares. -/
theorem shares (x y z U V W w₁₂ w₁₃ w₂₃ : ℝ)
    (hu : 0 < U) (hv : 0 < V) (hw : 0 < W)
    (hp : 0 < w₁₂) (hq : 0 < w₁₃) (hr : 0 < w₂₃)
    (hs : x+y+z = 1)
    (h₁ : w₁₂*(y/V-x/U)+w₁₃*(z/W-x/U) = 0)
    (h₂ : w₁₂*(x/U-y/V)+w₂₃*(z/W-y/V) = 0)
    (h₃ : w₁₃*(x/U-z/W)+w₂₃*(y/V-z/W) = 0) :
    x = U/(U+V+W) ∧ y = V/(U+V+W) ∧ z = W/(U+V+W) := by
  obtain ⟨h,k⟩ := constantTriple _ _ _ _ _ _ hp hq hr h₁ h₂ h₃
  exact normalize _ _ _ _ _ _ hu hv hw hs h k

/-- After Euler's identity the boundary curl is ab times the derivative difference. -/
theorem curlFactor (a b L La Lb : ℝ) (he : L = a*La+b*Lb) :
    b*(a+L-b*Lb) - a*(b+L-a*La) = a*b*(La-Lb) := by
  rw [he]
  ring

theorem curl (a b L La Lb : ℝ) (ha : 0 < a) (hb : 0 < b)
    (he : L = a*La+b*Lb) (hc : b*(a+L-b*Lb) = a*(b+L-a*La)) :
    La = Lb := by
  have h := curlFactor a b L La Lb he
  rw [hc, sub_self] at h
  exact sub_eq_zero.mp ((mul_eq_zero.mp h.symm).resolve_left (mul_pos ha hb).ne')

/-- The positive square root satisfies the defining polynomial. -/
theorem root (a b c : ℝ) (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) :
    (Real.sqrt (a*b*c/(a+b+c)))^2 * (a+b+c) = a*b*c := by
  rw [Real.sq_sqrt (by positivity)]
  exact div_mul_cancel₀ _ (by positivity)

/-- Algebraic condition for the half-angle tangent sum. -/
theorem halfSum (a b c F : ℝ) (ha : 0 < a) (hb : 0 < b) (hc : 0 < c)
    (hf : F^2*(a+b+c) = a*b*c) :
    F^2/(a*b) + F^2/(a*c) + F^2/(b*c) = 1 := by
  field_simp
  linear_combination hf

/-- Denominator in the half-angle derivative. -/
theorem denominator (a b c F : ℝ) (hf : F^2*(a+b+c) = a*b*c) :
    (a^2+F^2)*(a+b+c) = a*(a+b)*(a+c) := by
  linear_combination hf

/-- Specialize the differentiated root equation in one direction. -/
theorem logPart (a b c F Fa : ℝ) (ha : 0 < a) (hb : 0 < b) (hc : 0 < c)
    (hp : 0 < F) (hf : F^2*(a+b+c) = a*b*c)
    (hd : 2*F*Fa*(a+b+c)+F^2 = b*c) :
    a*Fa/F = (b+c)/(2*(a+b+c)) := by
  apply (div_eq_div_iff hp.ne' (by positivity : (2*(a+b+c)) ≠ 0)).mpr
  apply mul_left_cancel₀ hp.ne'
  linear_combination a*hd - hf

/-- Off-diagonal response when y is the logarithmic share at b. -/
theorem response (a b c F y : ℝ) (ha : 0 < a) (hb : 0 < b) (hc : 0 < c)
    (hf : F^2*(a+b+c) = a*b*c) (hy : y = (a+c)/(2*(a+b+c))) :
    2*a*F*y/(a^2+F^2) = F/(a+b) := by
  rw [hy]
  field_simp
  linear_combination -F * hf

/-- Both boundary derivatives are fixed by the local ratio. -/
theorem boundaryShare (a b L La Lb : ℝ) (ha : 0 < a) (hb : 0 < b)
    (he : L = a*La+b*Lb) (hc : b*(a+L-b*Lb) = a*(b+L-a*La)) :
    La = L/(a+b) ∧ Lb = L/(a+b) := by
  have h := curl _ _ _ _ _ ha hb he hc
  rw [h] at he ⊢
  have h' : Lb = L/(a+b) := by
    apply (eq_div_iff (by positivity : a+b ≠ 0)).mpr
    rw [he]
    ring
  exact ⟨h',h'⟩

/-- A row of the angle response, including the derivative at the same site.
The derivative data are supplied as three polynomial identities. -/
theorem completeRow (a b c F Fa Fb Fc : ℝ)
    (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) (hp : 0 < F)
    (hf : F^2*(a+b+c) = a*b*c)
    (hda : 2*F*Fa*(a+b+c)+F^2 = b*c)
    (hdb : 2*F*Fb*(a+b+c)+F^2 = a*c)
    (hdc : 2*F*Fc*(a+b+c)+F^2 = a*b) :
    2*a*F*(b*Fb/F)/(a^2+F^2) = F/(a+b) ∧
    2*a*F*(c*Fc/F)/(a^2+F^2) = F/(a+c) ∧
    2*a*F*(a*Fa/F-1)/(a^2+F^2) = -(F/(a+b)+F/(a+c)) := by
  have fx := logPart a b c F Fa ha hb hc hp hf hda
  have fy : b*Fb/F = (a+c)/(2*(a+b+c)) := by
    rw [add_comm a b]
    exact logPart b a c F Fb hb ha hc hp (by linear_combination hf)
      (by linear_combination hdb)
  have fz : c*Fc/F = (a+b)/(2*(a+c+b)) := by
    rw [add_comm a c]
    exact logPart c a b F Fc hc ha hb hp (by linear_combination hf)
      (by linear_combination hdc)
  have e := response a b c F _ ha hb hc hf fy
  have g := response a c b F _ ha hc hb (by linear_combination hf) fz
  refine ⟨e,g,?_⟩
  have h : a*Fa/F-1 = -(b*Fb/F+c*Fc/F) := by
    rw [fx,fy,fz,add_right_comm a c b]
    field_simp
    ring
  rw [h,← e,← g]
  ring

#print axioms dissipation
#print axioms constantTriple
#print axioms normalize
#print axioms shares
#print axioms curlFactor
#print axioms curl
#print axioms root
#print axioms halfSum
#print axioms denominator
#print axioms logPart
#print axioms response
#print axioms boundaryShare
#print axioms completeRow

end Share332
