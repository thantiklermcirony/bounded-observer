import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/- Algebra used in Stretch.md. No curvature, optical inversion or data are formalised. -/
namespace StretchAudit

theorem common_mass_unit {A H k o m : ℝ}
    (hm : m ≠ 0) (identity : o = k * (A*H))
    (flux : k = m) (orbits : o = m) : A*H = 1 := by
  apply mul_left_cancel₀ hm
  rw [← flux, ← identity, mul_one, flux, orbits]

theorem split_compact {A w : ℝ} (ha : A ≠ 0)
    (hw : 2*A^2*w = 1-A^2) :
    1+w-1/A = (1-A)^2/(2*A^2) := by
  field_simp
  linarith

theorem flux_beta {beta gamma : ℝ}
    (h : 2*(beta-1/2)-gamma = 0) : 2*beta = 1+gamma := by
  linarith

theorem bending_clock {q t beta d : ℝ}
    (clock : beta=1+4*q-t/2) (bend : d=4+t) :
    d+2*beta=6+8*q := by
  linarith

theorem schwarzschild_response {q t beta : ℝ}
    (clock : beta=1+4*q-t/2) (b : beta=1) (optical : t= -1/4) :
    q= -1/32 := by
  linarith

theorem second_bend {q t beta d : ℝ}
    (clock : beta=1+4*q-t/2) (bend : d=4+t)
    (calibration : beta=1) (reciprocity : q=0) : d-15/4=1/4 := by
  linarith

end StretchAudit
