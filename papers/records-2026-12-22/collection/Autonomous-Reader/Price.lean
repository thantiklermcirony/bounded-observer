import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

namespace Price

theorem square (m x y g : ℝ) (hm : m ≠ 0) :
    (m^2*y^2/2 - x*g*y + (g*x)^2/(2*m^2))
      = m^2*(y-g*x/m^2)^2/2 := by
  field_simp
  ring

theorem potential (m x y g : ℝ) (hm : m ≠ 0) :
    0 ≤ (m^2*y^2/2 - x*g*y + (g*x)^2/(2*m^2)) := by
  rw [square m x y g hm]
  positivity

theorem energy (x t dq e d : ℝ) (hx : x ≠ 0)
    (hb : x^2*e + t*dq + x^2*d = 0) :
    -t*dq/x^2 = e+d := by
  rw [div_eq_iff (by positivity : x^2 ≠ 0)]
  linarith

theorem lower (p q u : ℝ) (hp : 10662/100000 ≤ p)
    (hq : 7903/100000 ≤ q)
    (h : p^2+q^2 ≤ 2*(4*(22/7)*(5/4)^3*8/105)*u) :
    47/10000 < u := by
  have a : ((10662:ℝ)/100000)^2 ≤ p^2 := by gcongr
  have b : ((7903:ℝ)/100000)^2 ≤ q^2 := by gcongr
  linarith

theorem lighter (s v d l : ℝ) (hs : 97/1000 ≤ s)
    (hl : l ≤ 1/1000000) (hw : |v-s| ≤ 152*l)
    (hd : 0 ≤ d) :
    468/100000 < v^2/2+d := by
  have h : 96848/1000000 ≤ v := by linarith [(abs_le.mp hw).1]
  have hh : ((96848:ℝ)/1000000)^2 ≤ v^2 := by gcongr
  linarith

theorem heavier (s v d l : ℝ) (hs : s ≤ 951/10000) (hv : 0 ≤ v)
    (hl : l ≤ 1/1000000) (hw : |v-s| ≤ 152*l)
    (hd : d ≤ 79*l) :
    v^2/2+d < 462/100000 := by
  have h : v ≤ 95252/1000000 := by linarith [(abs_le.mp hw).2]
  have hh : v^2 ≤ ((95252:ℝ)/1000000)^2 := by gcongr
  linarith

theorem separate (m p : ℝ) (hm : |m-1| ≤ 96/1000000) :
    (468/100000 < p → 467/100000 < p/m^2) ∧
    (p < 462/100000 → p/m^2 < 463/100000) := by
  have a : 999904/1000000 ≤ m := by linarith [(abs_le.mp hm).1]
  have b : m ≤ 1000096/1000000 := by linarith [(abs_le.mp hm).2]
  have mp : 0 < m := by linarith
  have low : ((999904:ℝ)/1000000)^2 ≤ m^2 := by gcongr
  have high : m^2 ≤ ((1000096:ℝ)/1000000)^2 := by gcongr
  constructor
  · intro h
    rw [lt_div_iff₀ (by positivity : 0 < m^2)]
    linarith
  · intro h
    rw [div_lt_iff₀ (by positivity : 0 < m^2)]
    linarith

theorem read (p r : ℝ) (hr : |r-p| ≤ 2/100000) :
    (467/100000 < p → 465/100000 < r) ∧
    (p < 463/100000 → r < 465/100000) := by
  constructor
  · intro h
    linarith [(abs_le.mp hr).1]
  · intro h
    linarith [(abs_le.mp hr).2]

#print axioms square
#print axioms potential
#print axioms energy
#print axioms lower
#print axioms lighter
#print axioms heavier
#print axioms separate
#print axioms read
end Price
