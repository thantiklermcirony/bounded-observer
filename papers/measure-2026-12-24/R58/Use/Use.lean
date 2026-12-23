import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Component algebra for a unit-speed turn in the U,b target plane.
c and s denote cosine and sine of the angle. Their derivatives and
the first-order tangent equations are premises. No PDE existence theorem
or interpretation of a field as a detector is formalized here.
-/
noncomputable section
namespace ClockUse

/-- In the clock variable U, these two primitives give b and the
reference clock parameter. The denominator stays positive on the arc. -/
theorem primitives {b c s j : ℝ → ℝ} {x k : ℝ}
    (hc : c x ≠ 0) (hu : c x^2+s x^2 = 1)
    (db : HasDerivAt b ((1+k*b x)*s x/c x) x)
    (dc : HasDerivAt c (-k*s x) x) (ds : HasDerivAt s (k*c x) x)
    (dj : HasDerivAt j (c x) x) :
    HasDerivAt (fun z => b z*c z) (s x) x ∧
    HasDerivAt (fun z => j z+b z*s z) ((1+k*b x)/c x) x := by
  constructor
  · convert db.fun_mul dc using 1
    field_simp
    ring
  · convert dj.fun_add (db.fun_mul ds) using 1
    field_simp
    linarith only [hu, congrArg (fun t => k*b x*t) hu]

/-- Target metric H² dU² + db². Derivatives here are in the free
clock parameter, p = H_U and k = H_b. -/
theorem geodesic {H c s : ℝ → ℝ} {x k p : ℝ} (h : 0 < H x)
    (dc : HasDerivAt c (-s x*k*c x/H x) x)
    (ds : HasDerivAt s (c x*k*c x/H x) x)
    (dh : HasDerivAt H (p*(c x/H x)+k*s x) x) :
    deriv (fun z => c z/H z) x + p/H x*(c x/H x)^2 +
      2*k/H x*(c x/H x)*s x = 0 ∧
    deriv s x - H x*k*(c x/H x)^2 = 0 := by
  rw [(dc.fun_div dh h.ne').deriv, ds.deriv]
  constructor <;> field_simp <;> ring

/-- Arbitrary spacetime derivatives p,q. This includes flux and energy,
and the same identity with either sign in the metric contraction. -/
theorem pullback {H c s : ℝ} (h : 0 < H) (hu : c^2+s^2 = 1) (p q : ℝ) :
    H^2*((c/H)*p)*((c/H)*q)+(s*p)*(s*q) = p*q := by
  field_simp
  linarith only [congrArg (fun z => z*p*q) hu]

theorem quarter {s c : ℝ} (hu : c^2+s^2 = 1) (hs : s = 1/2) (p q : ℝ) :
    (s*p)*(s*q) = p*q/4 ∧ (c*p)*(c*q) = 3*p*q/4 := by
  rw [hs] at hu ⊢
  constructor
  · ring
  · linarith only [congrArg (fun z => z*p*q) hu]

/-- For a reading at U - U_f ≥ 0.09 with absolute field error ≤ 0.02. -/
theorem active_read {b slope delay err : ℝ}
    (hb : -(1/4000:ℝ) ≤ b) (hs : 1/2 ≤ slope) (hd : 9/100 ≤ delay)
    (he : |err| ≤ 1/50) :
    11/500 < b + slope*delay + err := by
  have lo := (abs_le.mp he).1
  nlinarith

theorem inactive_read {b err : ℝ} (hb : |b| ≤ 1/5000) (he : |err| ≤ 1/50) :
    b + err < 11/500 := by linarith [(abs_le.mp hb).2, (abs_le.mp he).2]

#print axioms primitives
#print axioms geodesic
#print axioms pullback
#print axioms quarter
#print axioms active_read
#print axioms inactive_read
end ClockUse
