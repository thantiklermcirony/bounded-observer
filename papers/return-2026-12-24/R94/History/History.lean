import Mathlib
/-! Exact single-cohort transport identities and a uniform bound on
the effect of moving a pair total. -/
namespace BO94.History
noncomputable section

theorem pressure {m r s p D : ℝ} (hd : 0 < D)
    (H : D^2 = m^2+r^2*p) :
    r*s + r^2*p/D = r*s + D - m^2/D := by
  field_simp
  linarith

theorem transport {m r s p : ℝ} (hm : 0 < m) (hp : 0 ≤ p) :
    let D := Real.sqrt (m^2+r^2*p)
    HasDerivAt (fun a => a*s + Real.sqrt (m^2+a^2*p)) (s + r*p/D) r ∧
    r*(s + r*p/D) = r*s + r^2*p/D := by
  dsimp only
  have h := (((hasDerivAt_id' r).pow 2).mul_const p).const_add (m^2)
  have he := h.sqrt (show m^2+r^2*p ≠ 0 by positivity)
  have h1 := ((hasDerivAt_id' r).mul_const s).add he
  constructor
  · convert h1 using 1
    norm_num
    ring
  · ring

theorem bound {m r y D : ℝ} (hm : 0 < m) (h0 : 0 ≤ r) (h1 : r ≤ 1)
    (hy : m ≤ y) (hd : 0 < D) (he : D^2 = m^2+r^2*(y^2-m^2)) :
    0 ≤ r-r^2*y/D ∧ r-r^2*y/D ≤ 1/4 := by
  have hl : r*y ≤ D := by
    have h : 0 ≤ (1-r^2)*m^2 := mul_nonneg (by nlinarith) (sq_nonneg _)
    nlinarith
  have hu : D ≤ y := by
    have h : 0 ≤ (1-r^2)*(y^2-m^2) := mul_nonneg (by nlinarith) (by nlinarith)
    nlinarith
  constructor
  · exact sub_nonneg.mpr ((div_le_iff₀ hd).mpr (by nlinarith))
  · have h : r^2 ≤ r^2*y/D := (le_div_iff₀ hd).mpr
      (mul_le_mul_of_nonneg_left hu (sq_nonneg _))
    nlinarith [sq_nonneg (r-1/2)]

theorem constantWork {m d k : ℝ} (hm : 0 < m) (hk : 0 ≤ k) :
    ((d-k) + Real.sqrt (m^2 + k*(2*m+k))) - m = d := by
  rw [show m^2+k*(2*m+k)=(m+k)^2 by ring, Real.sqrt_sq (by positivity)]
  ring

#print axioms pressure
#print axioms transport
#print axioms bound
#print axioms constantWork
end
end BO94.History
