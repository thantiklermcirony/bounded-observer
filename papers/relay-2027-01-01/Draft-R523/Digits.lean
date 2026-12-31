import Mathlib.Tactic.Ring
import Mathlib.Data.Int.ModEq
import Mathlib.Algebra.Ring.Divisibility.Lemmas
import Mathlib.Tactic.LinearCombination

namespace Inside523.Digits

/-- The exact division of the phase difference is the stored residue.
The probe gives its least ternary digit. -/
theorem advance (a c h B e d u v : ℤ) (unit : a = 1 + 3*u)
    (old : c - a*h = B*e) (digit : e = d + 3*v) :
    c - a*(h+B*d) = (B*3)*(v-u*d) := by
  rw [unit] at old ⊢
  rw [digit] at old
  linear_combination old

theorem reachable (a c h B : ℤ) (unit : ∃ u : ℤ, a = 1 + 3*u)
    (start : B ∣ c - a*h) (t : ℕ) :
    ∃ k : ℤ, 0 ≤ k ∧ k < 3^t ∧ B * 3^t ∣ c - a*(h+B*k) := by
  obtain ⟨u,hu⟩ := unit
  induction t generalizing B h with
  | zero => exact ⟨0,by decide,by decide,by simpa using start⟩
  | succ t ih =>
    obtain ⟨e,he⟩ := start
    have step := advance a c h B e (e%3) u (e/3) hu he (by omega)
    obtain ⟨k,hk,small,hdiv⟩ := ih (h+B*(e%3)) (B*3) ⟨_,step⟩
    refine ⟨e%3+3*k,by omega,?_,?_⟩
    · rw [pow_succ]
      omega
    · rw [show h+B*(e%3+3*k) = h+B*(e%3)+B*3*k by ring, pow_succ', ← mul_assoc]
      exact hdiv

theorem unique (a c B i j : ℤ) (t : ℕ) (big : 0 < B)
    (small : 0 ≤ i ∧ i < 3^t) (small' : 0 ≤ j ∧ j < 3^t)
    (cancel : ∀ z : ℤ, 3^t ∣ a*z → 3^t ∣ z)
    (hi : B * 3^t ∣ c - a*(1+B*i))
    (hj : B * 3^t ∣ c - a*(1+B*j)) : i = j := by
  have h := dvd_sub hj hi
  rw [show c-a*(1+B*j)-(c-a*(1+B*i)) = B*(a*(i-j)) by ring] at h
  obtain ⟨x,hx⟩ := h
  rw [mul_assoc] at hx
  have d := cancel (i-j) ⟨x,mul_left_cancel₀ (ne_of_gt big) hx⟩
  rcases lt_trichotomy i j with less | same | more
  · have neg : (3:ℤ)^t ∣ j-i := by simpa using dvd_neg.mpr d
    have := Int.le_of_dvd (by omega) neg
    omega
  · exact same
  · have := Int.le_of_dvd (by omega) d
    omega

end Inside523.Digits

#print axioms Inside523.Digits.advance
#print axioms Inside523.Digits.reachable
#print axioms Inside523.Digits.unique
