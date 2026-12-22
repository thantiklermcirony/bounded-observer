import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Ring

namespace ReadMass

theorem plateau (v g u : ℝ) (hv : 27/8 ≤ v) (hg : g ≤ 2042/1000 * (275/1000))
    (hu : u ≤ 73/100) : u / (v-g) ≤ 275/1000 := by
  rw [div_le_iff₀ (by linarith : 0 < v-g)]
  linarith

theorem recover (m D S T : ℝ) (hD : D ≠ 0) (h : T-S+m^2*D=0) :
    (S-T)/D=m^2 := by
  rw [div_eq_iff hD]
  linarith

theorem tolerance (p d a b : ℝ) (hp : 0 ≤ p) (hu : p ≤ 4/9)
    (hd : 55/100 ≤ d) (ha : |a-p*d| ≤ 1/100) (hb : |b-d| ≤ 1/100) :
    |a/b-p| < 27/1000 := by
  obtain ⟨h₁,h₂⟩ := abs_le.mp ha
  obtain ⟨h₃,h₄⟩ := abs_le.mp hb
  have k : 0 < b := by linarith
  have s := mul_le_mul_of_nonneg_left h₃ hp
  have t := mul_le_mul_of_nonneg_left h₄ hp
  rw [abs_lt]
  constructor
  · rw [lt_sub_iff_add_lt,lt_div_iff₀ k]
    linarith
  · rw [sub_lt_iff_lt_add,div_lt_iff₀ k]
    linarith

theorem separate (a b x : ℝ) (gap : 13/144 ≤ b-a)
    (h₁ : |x-a| < 27/1000) (h₂ : |x-b| < 27/1000) : False := by
  linarith [(abs_lt.mp h₁).2,(abs_lt.mp h₂).1]

#print axioms plateau
#print axioms recover
#print axioms tolerance
#print axioms separate

end ReadMass
