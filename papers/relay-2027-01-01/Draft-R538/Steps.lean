import Mathlib.Tactic.Linarith
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.NormNum

namespace Inside538.Steps

theorem not420 (a b u v : ℤ) (ha : 1 ≤ a) (hb : 1 ≤ b)
    (hu : 1 ≤ u) (hv : 1 ≤ v) (left : a+b ≤ 23) (right : u+v ≤ 23) :
    v*a-u*b ≠ 420 := by
  intro h
  have low : 1 ≤ u*b := by nlinarith
  have biga : 20 ≤ a := by
    by_contra! h'
    have : v*a ≤ 418 := mul_le_mul (by omega : v ≤ 22) (by omega : a ≤ 19)
      (by omega) (by omega)
    omega
  have bigv : 20 ≤ v := by
    by_contra! h'
    have : v*a ≤ 418 := mul_le_mul (by omega : v ≤ 19) (by omega : a ≤ 22)
      (by omega) (by omega)
    omega
  have hi : u*b ≤ 9 := mul_le_mul (by omega : u ≤ 3) (by omega : b ≤ 3)
    (by omega) (by omega)
  have ha' : a ≤ 22 := by omega
  have hv' : v ≤ 22 := by omega
  interval_cases a <;> interval_cases v <;> omega

theorem uniqueRatio (a b u v : ℤ) (ha : 1 ≤ a) (hb : 1 ≤ b)
    (hu : 1 ≤ u) (hv : 1 ≤ v) (left : a+b ≤ 23) (right : u+v ≤ 23)
    (r3 : 3 ∣ v*a-u*b) (r4 : 4 ∣ v*a-u*b)
    (r5 : 5 ∣ v*a-u*b) (r7 : 7 ∣ v*a-u*b) : v*a = u*b := by
  have one : v*a ≤ 484 := mul_le_mul (by omega : v ≤ 22) (by omega : a ≤ 22)
    (by omega) (by omega)
  have two : u*b ≤ 484 := mul_le_mul (by omega : u ≤ 22) (by omega : b ≤ 22)
    (by omega) (by omega)
  have lo : 1 ≤ v*a := by nlinarith
  have hi : 1 ≤ u*b := by nlinarith
  have np := not420 a b u v ha hb hu hv left right
  have nn := not420 b a v u hb ha hv hu (by omega) (by omega)
  have div : 420 ∣ v*a-u*b := by
    obtain ⟨m,h⟩ := r3
    obtain ⟨n,i⟩ := r4
    obtain ⟨o,j⟩ := r5
    obtain ⟨p,k⟩ := r7
    exact ⟨(-1)*m + (1)*n + (-1)*o + (2)*p, by omega⟩
  omega

end Inside538.Steps

#print axioms Inside538.Steps.not420
#print axioms Inside538.Steps.uniqueRatio
