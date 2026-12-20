import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/- Scalar estimates for the weak return experiment.
   The spectral identities and the construction of the tube are paper proofs. -/
namespace Probe
theorem residue_bound {a D δ : ℝ} (ha : 0 ≤ a) (hd : 0 < δ)
    (h : a * δ ≤ D) (eq : D = δ) : 1/2 ≤ 1/(1+a) := by
  have le : a ≤ 1 := le_of_mul_le_mul_right (by linarith : a*δ ≤ 1*δ) hd
  rw [le_div_iff₀ (by positivity)]
  linarith

theorem quarter {w R : ℝ} (hw : 1/2 ≤ w) (hr : w^2 ≤ R) : 1/4 ≤ R := by
  nlinarith

theorem kernel_bound {s y : ℝ} (h : y ≤ 1) (h' : s^2*y ≤ 1) :
    y ≤ 2/(1+s^2) := by
  rw [le_div_iff₀ (by positivity)]
  linarith

theorem resolvent_bound {a b m : ℝ} (hm : 0 < m) (hb : m ≤ b) :
    b/(a^2+b^2) ≤ 1/m := by
  have p : 0 < b := hm.trans_le hb
  rw [div_le_div_iff₀ (by positivity) hm]
  nlinarith [mul_le_mul_of_nonneg_left hb p.le, sq_nonneg a]

theorem weighted_window {T h c R good bad b : ℝ}
    (ht : 0 < T) (hh : 0 < h) (hc : 0 < c)
    (split : R = good + bad)
    (core : good ≤ (4/T)*(1/(h^2*c))) (tail : bad ≤ b) :
    R ≤ 4/(T*h^2*c)+b := by
  rw [split]
  apply add_le_add _ tail
  convert core using 1
  field_simp

theorem scaled {h c : ℝ} (hh : 0 < h) (hc : 0 < c) :
    4/((1/h^3)*h^2*c) = 4*h/c := by
  field_simp

theorem finite_test {T h c b R : ℝ} (ht : 0 < T) (hh : 0 < h) (hc : 0 < c)
    (long : 32 < T*h^2*c) (small : b ≤ 1/8)
    (estimate : R ≤ 4/(T*h^2*c)+b) : R < 1/4 := by
  have lt : 4/(T*h^2*c) < 1/8 := by
    rw [div_lt_iff₀ (by positivity)]
    linarith
  linarith

#print axioms residue_bound
#print axioms quarter
#print axioms kernel_bound
#print axioms resolvent_bound
#print axioms weighted_window
#print axioms scaled
#print axioms finite_test
end Probe
