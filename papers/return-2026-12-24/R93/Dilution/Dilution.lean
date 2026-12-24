import Mathlib

/-! Density obstruction. K=n k and W=n w at fixed proper rate. -/
namespace BO93.Dilution
noncomputable section

def invSpeed (n w k y g : ℝ) := (n*k)*(n*w-y^2*g)/(g*(n*w))

theorem compliance {n w k y g : ℝ} (hn : 0 < n) (hw : 0 < w) (hg : 0 < g) :
    invSpeed n w k y g = n*k*(1/g-y^2/(n*w)) := by
  unfold invSpeed
  field_simp

theorem curvature {n w y g a b : ℝ} (hn : 0 < n) (hw : 0 < w) (hg : 0 < g) :
    n^2*a^2/g - n^2*b/2 - g^2*y^2/(n*w) =
      n^2*g^2/2 * (2*a^2/g^3 - b/g^2 - 2*y^2/(w*n^3)) := by
  field_simp

theorem noTilt {n w y g a b : ℝ} (hn : 0 < n) (hw : 0 < w) (hg : 0 < g)
    (ht : n^2*a^2/g - n^2*b/2 - g^2*y^2/(n*w) ≤ 0) :
    2*a^2/g^3 - b/g^2 - 2*y^2/(w*n^3) ≤ 0 := by
  rw [curvature hn hw hg] at ht
  exact nonpos_of_mul_nonpos_right ht (by positivity)

theorem chord {r n m t u v k : ℝ}
    (hr : 0 < r) (hl : r < n) (hh : n < m) (hk : 0 < k)
    (hu : 1 ≤ r*k*u) (hv : 1 ≤ m*k*v)
    (hc : (m-n)*u + (n-r)*v ≤ (m-r)*t) :
    n*(m+r-n) ≤ r*m*(n*k*t) := by
  have hn : 0 < n := by linarith
  have hm : 0 < m := by linarith
  apply le_of_mul_le_mul_left _ (sub_pos.mpr (hl.trans hh))
  linarith only [
    mul_le_mul_of_nonneg_left hu (show 0 ≤ n*m*(m-n) from
      mul_nonneg (by positivity) (sub_nonneg.mpr hh.le)),
    mul_le_mul_of_nonneg_left hv (show 0 ≤ n*r*(n-r) from
      mul_nonneg (by positivity) (sub_nonneg.mpr hl.le)),
    mul_le_mul_of_nonneg_left hc (show 0 ≤ n*r*m*k by positivity)]

theorem noDilute {n m z : ℝ} (hn : 0 < n) (hm : n < m)
    (hz : 1 ≤ z) (h : ∀ r : ℝ, 0 < r → r < n → n*(m+r-n) ≤ r*m*z) :
    False := by
  have hm' : 0 < m := by linarith
  have hz' : 0 < z := by linarith
  let r := n*(m-n)/(2*m*z)
  have hr : 0 < r := div_pos (mul_pos hn (sub_pos.mpr hm)) (by positivity)
  have hu : r < n := by
    unfold r
    apply (div_lt_iff₀ (by positivity : 0 < 2*m*z)).mpr
    nlinarith [mul_le_mul_of_nonneg_left hz (show 0 ≤ n*m by positivity)]
  have he : r*(2*m*z) = n*(m-n) := div_mul_cancel₀ _ (by positivity)
  linarith only [h r hr hu, he, mul_pos hn hr, mul_pos hn (sub_pos.mpr hm)]

/-- Spatial stability condition with zero aligned and zero vacuum costs.
The two midpoint inequalities are the only convexity inputs. -/
theorem noCost (C : ℝ → ℝ → ℝ) (n p : ℝ)
    (align : C n 0 = 0) (align' : C (2*n) 0 = 0) (vac : C 0 (2*p) = 0)
    (symm : C n (-p) = C n p)
    (a : 2 * C n 0 ≤ C n p + C n (-p))
    (b : 2 * C n p ≤ C (2*n) 0 + C 0 (2*p)) :
    C n p = 0 := by linarith

#print axioms noCost
#print axioms compliance
#print axioms curvature
#print axioms noTilt
#print axioms chord
#print axioms noDilute
end
end BO93.Dilution
