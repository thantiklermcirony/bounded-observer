import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

namespace Scale483

theorem gram (d s t k : ℝ) (g : d*(s-d^2) ≤ 2*t) (h : k ≤ d) :
    d*(s-d^2-2) ≤ 2*(t-k) := by linarith

theorem threshold (d s t k : ℝ) (g : d*(s-d^2) ≤ 2*t) (h : k ≤ d)
    (p : 0 < d) (w : d^2+2 < s) : 0 < t-k := by
  have b := gram d s t k g h
  linarith [mul_pos p (show 0 < s-d^2-2 by linarith)]

theorem linearSpot (d s₀ t₀ p : ℝ) (e : 2*t₀ = d*(s₀-d^2)) :
    2*(p*d^3+(1-p)*t₀-d) = d*(p*(3*d^2)+(1-p)*s₀-d^2-2) := by
  linear_combination (1-p)*e

theorem phaseRows (d : ℝ) :
    2*((-d^3+9*d)/8) = d*(3*(d^2+3)/4-d^2) ∧
    2*(-d^3/8) = d*(3*d^2/4-d^2) := by constructor <;> ring

theorem qubit (s k t : ℝ) (sum : t+k = s-2) (h : k ≤ 2)
    (low : -s ≤ 3*t) (high : 3*t ≤ 2*s) :
    max (2-5*s/3) (s-6) ≤ t-k ∧ t-k ≤ 2+s/3 := by
  exact ⟨max_le (by linarith) (by linarith),by linarith⟩

theorem blind (s : ℝ) :
    max (2-5*s/3) (s-6) ≤ 0 ↔ 6/5 ≤ s ∧ s ≤ 6 := by
  rw [max_le_iff]
  constructor <;> rintro ⟨u,v⟩ <;> constructor <;> linarith

theorem ambiguity (s k t : ℝ) (sum : t+k=s-2) (h : k ≤ 2)
    (low : -s ≤ 3*t) (high : 3*t ≤ 2*s) :
    |(-2+2*s+2*t-k)/36 - (5*s/3-2)/24 - ((2+s/3)+max (2-5*s/3) (s-6))/48| ≤ 1/8 := by
  have w := qubit s k t sum h low high
  have z : (2+s/3)-max (2-5*s/3) (s-6) ≤ 6 := by
    by_cases e : s ≤ 3
    · linarith [le_max_left (2-5*s/3) (s-6)]
    · linarith [le_max_right (2-5*s/3) (s-6)]
  apply abs_le.mpr
  constructor <;> linarith

theorem qubitScore (s k t f : ℝ) (sum : t+k=s-2) (h : 36*f= -2+2*s+2*t-k) :
    24*f = 5*s/3-2+(t-k) := by linarith

theorem scalarTransfer (l u z : ℝ) :
    (-2*l)*(-2*l*u)*(-2*z) = -8*l^2*u*z := by ring

theorem invert (d l u z p : ℝ) (hl : l ≠ 0) (hu : u ≠ 0)
    (e : d^12*p = -8*l^2*u*z) : -(d^12*p)/(8*l^2*u) = z := by
  rw [e]
  field_simp

theorem knownSign (p q : ℝ) (hp : 0 < p) (hq : 0 < q) (h : p*p=q*q) :
    p = q := by
  have n := ne_of_gt (add_pos hp hq)
  apply mul_left_cancel₀ n
  nlinarith

end Scale483

#print axioms Scale483.gram
#print axioms Scale483.threshold
#print axioms Scale483.linearSpot
#print axioms Scale483.phaseRows
#print axioms Scale483.qubit
#print axioms Scale483.blind
#print axioms Scale483.ambiguity
#print axioms Scale483.qubitScore
#print axioms Scale483.scalarTransfer
#print axioms Scale483.invert
#print axioms Scale483.knownSign
