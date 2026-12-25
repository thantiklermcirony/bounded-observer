import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

namespace Choice128
noncomputable section

-- q is the probability of switching on a switch request. p is the
-- probability of switching on a stay request. Assume binary responses.
def contrast (p q : ℝ) := q-p

theorem balanced (p q : ℝ) :
    (q + (1-p))/2 = (1+contrast p q)/2 := by
  unfold contrast
  ring

theorem direction_only (p q t : ℝ) :
    contrast (p+t) (q+t) = contrast p q := by
  unfold contrast
  ring

theorem two_gains (p q p' q' : ℝ) :
    contrast p' q' - contrast p q = (q'-q) + ((1-p')-(1-p)) := by
  unfold contrast
  ring

theorem hidden_cost (p q : ℝ) :
    contrast p q < contrast (p+1/10) (q+3/10) ∧ 1-(p+1/10) < 1-p := by
  unfold contrast
  constructor <;> linarith

-- A common binary observation with probabilistic decoder. A hidden
-- instruction has identical output distributions if p = q.
def act (p r s : ℝ) := p*r+(1-p)*s

theorem factor (p q r s : ℝ) :
    contrast (act p r s) (act q r s) = (r-s)*contrast p q := by
  unfold contrast act
  ring

theorem loss (p q r s : ℝ) (hr : 0 ≤ r) (hr' : r ≤ 1)
    (hs : 0 ≤ s) (hs' : s ≤ 1) :
    |contrast (act p r s) (act q r s)| ≤ |contrast p q| := by
  rw [factor,abs_mul]
  apply mul_le_of_le_one_left (abs_nonneg _)
  rw [abs_le]
  constructor <;> linarith

-- Comparison of two fair independent assignments. The fixed potential
-- responses below are signed: +1 switch, -1 stay.
theorem random_mean (cs ct qs qt : ℝ) :
    (2*cs - 2*ct - 2*qs + 2*qt)/4 = (cs-ct)/2 - (qs-qt)/2 := by ring

theorem range (a b : ℝ) (ha : |a| ≤ 1) (hb : |b| ≤ 1) :
    |(a-b)/2| ≤ 1 := by
  rw [abs_le]
  constructor <;> linarith [(abs_le.mp ha).1, (abs_le.mp ha).2,
    (abs_le.mp hb).1, (abs_le.mp hb).2]

theorem missing (obs trueSum m n : ℝ) (hn : 0 < n)
    (err : |trueSum-obs| ≤ 2*m) :
    (obs-2*m)/n ≤ trueSum/n ∧ trueSum/n ≤ (obs+2*m)/n := by
  constructor
  · exact div_le_div_of_nonneg_right (by linarith [(abs_le.mp err).1]) hn.le
  · exact div_le_div_of_nonneg_right (by linarith [(abs_le.mp err).2]) hn.le

end
end Choice128

#print axioms Choice128.balanced
#print axioms Choice128.direction_only
#print axioms Choice128.two_gains
#print axioms Choice128.hidden_cost
#print axioms Choice128.factor
#print axioms Choice128.loss
#print axioms Choice128.random_mean
#print axioms Choice128.range
#print axioms Choice128.missing
