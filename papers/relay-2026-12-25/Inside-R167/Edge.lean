import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Analysis.Real.Sqrt

namespace Edge
/-- The scalar two-tilt witness. The entropy loss and global supports
are hypotheses. No commutation or spectral calculus is encoded here. -/
theorem tilt {b t h ap am bp bm high low loss : ℝ} (b0 : 0 ≤ b) (t0 : 0 < t)
    (pp : b*h+t*high ≤ b*ap+t*bp+loss)
    (mm : b*h-t*low ≤ b*am-t*bm+loss)
    (capP : ap ≤ h) (capM : am ≤ h) :
    high-low-2*loss/t ≤ bp-bm := by
  rw [sub_le_comm,le_div_iff₀ t0]
  nlinarith [mul_le_mul_of_nonneg_left capP b0,mul_le_mul_of_nonneg_left capM b0]

/-- Treat a radial response in the normalized trace metric. -/
theorem radial {b t r a : ℝ} (live : 0 < b) (pos : 0 < t) (a0 : 0 ≤ a) (bound : a ≤ r) :
    2*t*a/Real.sqrt (b^2+t^2) ≤ 2*t*r/b := by
  have root : b ≤ Real.sqrt (b^2+t^2) := by
    rw [Real.le_sqrt (by linarith) (by positivity)]
    nlinarith [sq_nonneg t]
  have r0 : 0 ≤ r := by linarith
  rw [div_le_div_iff₀ (live.trans_le root) live]
  exact mul_le_mul (mul_le_mul_of_nonneg_left bound (by positivity)) root live.le (by positivity)

theorem edgeGap {w t b r loss d : ℝ} (t0 : 0 < t) (b0 : 0 < b)
    (wide : 4*d ≤ w) (budget : 2*loss ≤ t*d) (small : 2*t*r ≤ b*d) :
    3*d ≤ w-2*loss/t ∧ 2*t*r/b ≤ d := by
  have m : 2*loss/t ≤ d := by
    rw [div_le_iff₀ t0]
    linarith
  constructor
  · linarith
  · rw [div_le_iff₀ b0]
    linarith

theorem sampled {exact observed d : ℝ} (pos : 0 < d)
    (large : 3*d ≤ exact) (mesh : exact-observed ≤ d/2) : 2*d < observed := by linarith

theorem sampledSmall {exact observed d : ℝ} (pos : 0 < d)
    (small : exact ≤ d) (err : observed-exact ≤ d/2) : observed < 2*d := by linarith

end Edge
#print axioms Edge.tilt
#print axioms Edge.radial
#print axioms Edge.edgeGap
#print axioms Edge.sampled
#print axioms Edge.sampledSmall
