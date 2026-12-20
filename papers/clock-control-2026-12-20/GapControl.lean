import Mathlib

/- Algebra and calculus for the strip-control argument.
   The covariance formulas and the physical class of operations are separate inputs. -/
namespace GapControl

/-- Translating a real shear parameter does not change the set of attainable costs. -/
theorem translate_range (f : ℝ → ℝ) (s : ℝ) :
    Set.range (fun u => f (u + s)) = Set.range f := by
  ext v
  constructor
  · rintro ⟨u, rfl⟩
    exact ⟨u + s, rfl⟩
  · rintro ⟨u, rfl⟩
    exact ⟨u - s, by simp⟩

/-- Other parameters can vary freely during the optimization. -/
theorem strip_inf {ι : Type} (f : ι → ℝ → ℝ) (s : ℝ) :
    (⨅ i, ⨅ u, f i (u + s)) = (⨅ i, ⨅ u, f i u) := by
  apply iInf_congr
  intro i
  exact congrArg sInf (translate_range (f i) s)

/-- The compensating choice preserves the cost exactly without stationarity. -/
theorem transport (f : ℝ → ℝ) (u s : ℝ) : f (u - s + s) = f u := by
  rw [sub_add_cancel]

/-- A fixed split is stationary along the shear if its chart derivative vanishes. -/
theorem frozen (f : ℝ → ℝ) (u : ℝ) (h : HasDerivAt f 0 u) :
    HasDerivAt (fun s => f (u + s)) 0 0 := by
  have ht : HasDerivAt (fun s : ℝ => u + s) 1 0 := by
    simpa using (hasDerivAt_id' (0 : ℝ)).const_add u
  have hf : HasDerivAt f 0 (u + (0 : ℝ)) := by simpa using h
  simpa [Function.comp_def] using hf.comp 0 ht

/-- The local shear is canonical on two position-momentum pairs. -/
theorem pairing (q₀ q₁ p₀ p₁ s : ℝ) :
    (q₀ + s*q₁)*p₀ + q₁*(p₁ - s*p₀) = q₀*p₀ + q₁*p₁ := by ring

/-- No linear term in the change of ordinary energy when the two correlators agree. -/
theorem energy (s c v a b : ℝ) (h : a = b) :
    ((-2*s*a + s^2*c) + (2*s*b + s^2*v))/2 = s^2*(c+v)/2 := by
  rw [h]
  ring

/-- The direct-clock change has positive slope for negative momentum covariance. -/
theorem clock_slope (p v : ℝ) (hp : p < 0) :
    HasDerivAt (fun s : ℝ => Real.pi/2 * (-2*s*p + s^2*v)) (-Real.pi*p) 0 ∧
      0 < -Real.pi*p := by
  constructor
  · convert ((((hasDerivAt_id' (0 : ℝ)).const_mul (-2)).mul_const p).add
      (((hasDerivAt_id' (0 : ℝ)).pow 2).mul_const v)).const_mul (Real.pi/2) using 1
    ring
  · exact mul_pos_of_neg_of_neg (neg_neg_of_pos Real.pi_pos) hp

/-- A positive gap contribution allows any target response. -/
theorem tune (target direct a : ℝ) (h : 0 < a) :
    direct + ((target-direct)/a)*a = target := by
  rw [div_mul_cancel₀ _ h.ne']
  ring

/-- The same room reading cannot agree for two distinct gap controls. -/
theorem incompatible (room direct a x y : ℝ) (h : 0 < a) (hne : x ≠ y)
    (hx : room = direct + x*a) : room ≠ direct + y*a := by
  intro hy
  exact hne (mul_right_cancel₀ h.ne' (add_left_cancel (hx.symm.trans hy)))

end GapControl
