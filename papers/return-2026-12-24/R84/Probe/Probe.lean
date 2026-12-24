import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace Probe
noncomputable section

def contrast (a r : ℝ) := 2*r-a

theorem single_drive (c : ℝ) :
    contrast ((1-c)/2) ((1-c)/4) = 0 := by
  unfold contrast
  ring

theorem pool (a b r s p : ℝ) :
    contrast (p*a+(1-p)*b) (p*r+(1-p)*s) =
    p*contrast a r+(1-p)*contrast b s := by
  unfold contrast
  ring

theorem curve (x y z : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) (hz : 0 ≤ z)
    (h1 : x^2=49/4) (h2 : y^2=73/4) (h3 : z^2=97/4) :
    0 < z-y ∧ z-y < y-x ∧ y-x < 1 := by
  have a : x=7/2 := by nlinarith
  have b : 17/4 < y := by nlinarith
  have c : y < 9/2 := by nlinarith
  have d : z < 5 := by nlinarith
  have e : 9/2 < z := by nlinarith
  exact ⟨by linarith,by linarith,by linarith⟩

theorem finite_separation (a r a₀ r₀ u : ℝ)
    (h1 : a₀ ≤ 73038547/100000000) (h2 : 87712762/100000000 ≤ 2*r₀)
    (h3 : a-a₀ ≤ 2*u) (h4 : 2*r₀-2*r ≤ 2*u) (hu : u ≤ 2/1024) :
    138/1000 < contrast a r := by
  unfold contrast
  linarith

theorem statistical_margin (n : ℝ) (h : 2500 ≤ n) :
    461/100 < 2*n*(69/1000)^2/5 := by linarith

theorem error_budget (a r a' r' e : ℝ) (ha : |a'-a| ≤ e) (hr : |r'-r| ≤ e) :
    |contrast a' r'-contrast a r| ≤ 3*e := by
  obtain ⟨ha1,ha2⟩ := abs_le.mp ha
  obtain ⟨hr1,hr2⟩ := abs_le.mp hr
  unfold contrast
  exact abs_le.mpr ⟨by linarith,by linarith⟩

end
end Probe

#print axioms Probe.single_drive
#print axioms Probe.pool
#print axioms Probe.curve
#print axioms Probe.finite_separation
#print axioms Probe.statistical_margin
#print axioms Probe.error_budget
