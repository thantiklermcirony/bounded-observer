import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace Mass
noncomputable section

theorem gap {E x y z : ℝ}
    (shell : E=0 ∨ E^2=1+x^2+y^2+z^2 ∨ 7/4 ≤ E) :
    1/4 ≤ |E-3/2| ∨ 1/4 ≤ |x| ∨ 1/4 ≤ |y| ∨ 1/4 ≤ |z| := by
  by_contra! h
  obtain ⟨a,b,c,d⟩ := h
  have small (r : ℝ) (g : |r| < 1/4) : r^2 < 1/16 := by
    nlinarith [abs_nonneg r,sq_abs r]
  have t := abs_lt.mp a
  rcases shell with s | s | s
  · linarith
  · nlinarith [small _ b,small _ c,small _ d]
  · linarith

theorem near {E x y z : ℝ} (positive : 3/2 ≤ E)
    (shell : E^2 = (3/2)^2+x^2+y^2+z^2)
    (a : x^2 ≤ (1/32)^2) (b : y^2 ≤ (1/32)^2) (c : z^2 ≤ (1/32)^2) :
    E-3/2 ≤ 1/32 ∧ 33/100 ≤ 1/(2*E) := by
  have upper : E ≤ 151/100 := by nlinarith
  constructor
  · linarith
  · rw [le_div_iff₀ (by linarith : 0 < 2*E)]
    linarith

theorem high {m : ℝ} (h : 7/10*(33/100)*(5/6)^3*(23/24)^16 ≤ m) :
    1/16 < m := lt_of_lt_of_le (by norm_num) h

theorem margins {a b u v : ℝ} (lower : 1/16 ≤ a) (upper : b ≤ 1/256)
    (x : |u-a| ≤ 11/8192) (y : |v-b| ≤ 11/8192) :
    229/8192 ≤ u-17/512 ∧ 229/8192 ≤ 17/512-v := by
  constructor <;> linarith [(abs_le.mp x).1,(abs_le.mp y).2]

end
end Mass

#print axioms Mass.gap
#print axioms Mass.near
#print axioms Mass.high
#print axioms Mass.margins
