import Mathlib
namespace Expansion

-- q and g are the magnitudes of momentum and gradient. b is the
-- positive gradient derivative evaluated on the integration ray.
theorem pointwise (q g b : ℝ) (hb : 0 < b) :
    2*q*g ≤ q^2/b+b*g^2 := by
  field_simp
  nlinarith [sq_nonneg (q-b*g)]

theorem equality (q g b : ℝ) (hb : 0 < b) :
    q^2/b+b*g^2 = 2*q*g ↔ q=b*g := by
  constructor
  · intro e
    field_simp at e
    have hs : (q-b*g)^2 = 0 := by nlinarith [e]
    exact sub_eq_zero.mp (sq_eq_zero_iff.mp hs)
  · intro e
    rw [e]
    field_simp
    ring

-- d = -gamma * Hdot. u = (physical gradient)/sqrt(3).
theorem rateBound (q u b d : ℝ) (hb : 0 < b)
    (h : d = q^2/b + b*u^2) : 2*q*u ≤ d := by
  rw [h]
  exact pointwise _ _ _ hb

-- Each root v=q/b obeys the time-rate reconstruction rule.
theorem twoRates (q u b d v : ℝ) (hb : 0 < b)
    (h : d = q^2/b + b*u^2) (hv : v=q/b) :
    q*v^2-d*v+q*u^2=0 := by
  rw [h,hv]
  field_simp
  ring

-- Width of the rescaled density after substituting the transported derivative.
theorem width (r : ℝ) (hne : 1-r ≠ 0) :
    4 + 4*r/(1-r) = 4/(1-r) := by
  field_simp
  ring

-- Propagate simultaneous interval bounds to any pair of redshifts.
theorem pairBound (Xi di dj lo hi span : ℝ) (hs : 0 < span)
    (h : Xi*span ≤ dj-di) (hiBound : dj ≤ hi) (loBound : lo ≤ di) :
    Xi ≤ (hi-lo)/span := by
  rw [le_div_iff₀ hs]
  linarith

#print axioms pointwise
#print axioms equality
#print axioms rateBound
#print axioms twoRates
#print axioms width
#print axioms pairBound
end Expansion
