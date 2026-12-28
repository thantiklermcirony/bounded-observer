import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-!
R343. Localization from scalar inequalities. The two partial-transpose
tests supply the separate assumptions c^2 ≤ P and c^2 ≤ Q. The diagonal
data supply the bounds on the mean and on the top harmonic.
-/

namespace Locate343

variable {u v c m P Q : ℝ}

/-- If the first factor has crossed half the budget, increasing it
cannot improve the largest possible product. -/
theorem budget {t b : ℝ} (ht : 0 ≤ t) (htb : b ≤ 2 * t)
    (htu : t ≤ u) (hsum : u + v ≤ b) :
    u * v ≤ t * (b - t) := by
  have hu := ht.trans htu
  have h₁ := mul_nonneg hu (show 0 ≤ b - (u + v) by linarith only [hsum])
  have h₂ := mul_nonneg (sub_nonneg.mpr htu)
    (show 0 ≤ u + t - b by linarith only [htu, htb])
  linarith only [h₁, h₂]

/-- Apply the budget inequality at the two numerical endpoints. -/
theorem product (hc : 0.06541990 ≤ c) (hu : c ≤ u)
    (mass : 2 * (u + v) ≤ m) (hm : m ≤ 0.20191930) :
    u * v ≤ 0.06541990 * (0.20191930 / 2 - 0.06541990) :=
  budget (by norm_num) (by norm_num) (hc.trans hu) (by linarith only [mass, hm])

/-- A positive partial transpose on the state supplies the minor bound on P. -/
theorem state (hc : 0.06541990 ≤ c) (minor : c^2 ≤ P) :
    0.004279 < P := by
  have h := mul_nonneg (sub_nonneg.mpr hc)
    (show 0 ≤ c + 0.06541990 by linarith only [hc])
  linarith only [minor, h]

/-- A positive partial transpose on the effect supplies the minor bound on Q.
The joint product identity then forces a small value of P. -/
theorem effect (hc : 0.06541990 ≤ c) (hu : c ≤ u) (hv : 0 ≤ v)
    (mass : 2 * (u + v) ≤ m) (hm : m ≤ 0.20191930)
    (hP : 0 ≤ P) (id : P * Q = (u * v)^2) (minor : c^2 ≤ Q) :
    P < 0.001264 := by
  have h := product hc hu mass hm
  have hc' : (0 : ℝ) ≤ 0.06541990 := by norm_num
  have uv := mul_nonneg ((hc'.trans hc).trans hu) hv
  have sq := pow_le_pow_left₀ uv h 2
  have q := (pow_le_pow_left₀ hc' hc 2).trans minor
  have p := mul_le_mul_of_nonneg_left q hP
  linarith only [sq, p, id]

/-- The numerical intervals for the same P are disjoint. -/
theorem incompatible (hc : 0.06541990 ≤ c) (hu : c ≤ u) (hv : 0 ≤ v)
    (mass : 2 * (u + v) ≤ m) (hm : m ≤ 0.20191930)
    (id : P * Q = (u * v)^2) (hstate : c^2 ≤ P) (heffect : c^2 ≤ Q) : False := by
  have high := state hc hstate
  have low := effect hc hu hv mass hm ((sq_nonneg c).trans hstate) id heffect
  linarith only [high, low]

#print axioms budget
#print axioms product
#print axioms state
#print axioms effect
#print axioms incompatible

end Locate343
