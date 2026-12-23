import Mathlib

/-! A symmetric pair of square roots in the R53 finite experiment.
Remainder estimates are pointwise. The integration and lab model are in Switch.md. -/

namespace CausalGate
noncomputable section
open Real

def halfPair (t : ℝ) := (√(1+t) + √(1-t)) / 2

theorem pair_square {t : ℝ} (h : |t| ≤ 1) :
    2 * (halfPair t)^2 = 1 + √(1 - t^2) := by
  obtain ⟨l,r⟩ := abs_le.mp h
  have a : 0 ≤ 1 + t := by linarith
  have b : 0 ≤ 1 - t := by linarith
  have prod : √(1+t) * √(1-t) = √(1-t^2) := by
    rw [← Real.sqrt_mul a]
    congr 1
    ring
  unfold halfPair
  nlinarith only [prod, Real.sq_sqrt a, Real.sq_sqrt b]

theorem pair_bounds {t : ℝ} (h : |t| ≤ 1) :
    1/2 ≤ halfPair t ∧ halfPair t ≤ 1 := by
  have a := pair_square h
  have b : 0 ≤ halfPair t := by unfold halfPair; positivity
  have c : √(1 - t^2) ≤ 1 := Real.sqrt_le_one.mpr (by nlinarith [sq_nonneg t])
  constructor
  · nlinarith [Real.sqrt_nonneg (1-t^2)]
  · nlinarith

theorem pair_identity {t : ℝ} (h : |t| ≤ 1) :
    t^2 = 4 * (halfPair t)^2 * (1 + halfPair t) * (1 - halfPair t) := by
  have h2 : 0 ≤ 1 - t^2 := by nlinarith [sq_abs t, abs_nonneg t]
  have b : √(1-t^2) = 2 * (halfPair t)^2 - 1 := by linarith [pair_square h]
  have a := Real.sq_sqrt h2
  rw [b] at a
  linarith only [a]

theorem quadratic_window {t : ℝ} (h : |t| ≤ 1) :
    t^2 ≤ 8 * (1 - halfPair t) ∧ 8 * (1 - halfPair t) ≤ t^2 + 20 * t^4 := by
  obtain ⟨l,r⟩ := pair_bounds h
  have id := pair_identity h
  set a := halfPair t
  have a2 : 1 ≤ 4 * a^2 := by nlinarith
  have lo : 1 ≤ 4 * a^2 * (1+a) := one_le_mul_of_one_le_of_one_le a2 (by linarith)
  have rem : 1 - a ≤ t^2 := by
    nlinarith only [id, mul_le_mul_of_nonneg_right lo (show 0 ≤ 1-a by linarith)]
  have fac : 8 * (1-a) - t^2 = 4 * (1-a)^2 * (a^2+2*a+2) := by
    rw [id]
    ring
  constructor
  · have pos : 0 ≤ a := by linarith
    linarith only [fac, show 0 ≤ 4 * (1-a)^2 * (a^2+2*a+2) by positivity]
  · have k : a^2+2*a+2 ≤ 5 := by nlinarith
    have b := mul_le_mul_of_nonneg_left k (show 0 ≤ 4 * (1-a)^2 by positivity)
    have q := pow_le_pow_left₀ (show 0 ≤ 1-a by linarith) rem 2
    linarith only [b,q,fac]

theorem meter_root {u : ℝ} (h : 0 ≤ u) :
    √(1 + 2*u + u^2) = 1 + u := by
  rw [show 1+2*u+u^2 = (1+u)^2 by ring]
  exact Real.sqrt_sq (by linarith)

theorem signed_output (c s : ℝ) (unit : c^2 + s^2 = 1) :
    (c^2 + (1+s)^2)/4 - (c^2 + (1-s)^2)/4 = s ∧
    (c^2 + (1+s)^2)/4 + (c^2 + (1-s)^2)/4 = 1 := by
  constructor <;> linarith only [unit]

theorem causal_minimax {p q r : ℝ} (le : q ≤ p) :
    (p - q)/2 ≤ max |p-r| |q-r| := by
  have h := abs_sub_le p r q
  rw [abs_sub_comm r q, abs_of_nonneg (sub_nonneg.mpr le)] at h
  linarith [le_max_left |p-r| |q-r|, le_max_right |p-r| |q-r|]

theorem pressure_gap {v p d : ℝ} (hv : 0 < v)
    (a : |p| < 6 / v^3) (b : |d| + |p| < 2 / v^2) :
    0 < (-(6/v^3)+p) / (-(2/v^2)-(6/v^3)+d) ∧
    (-(6/v^3)+p) / (-(2/v^2)-(6/v^3)+d) < 1 := by
  have _v3 : 0 < v^3 := by positivity
  have lo : -(2/v^2)-(6/v^3)+d < -(6/v^3)+p := by linarith [le_abs_self d, neg_le_abs p]
  have hi : -(6/v^3)+p < 0 := by linarith [le_abs_self p]
  exact ⟨div_pos_of_neg_of_neg hi (lo.trans hi), (div_lt_one_of_neg (lo.trans hi)).mpr lo⟩

#print axioms pair_square
#print axioms pair_bounds
#print axioms pair_identity
#print axioms quadratic_window
#print axioms meter_root
#print axioms signed_output
#print axioms causal_minimax
#print axioms pressure_gap
end
end CausalGate
