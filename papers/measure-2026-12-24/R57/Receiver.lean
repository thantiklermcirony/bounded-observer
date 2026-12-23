import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Algebra.Order.Field.Basic

/- Algebraic interface from the normalized tensor law to a readable record.
   The smooth-data and spacetime estimates are analytic inputs, not axioms added here. -/
namespace InsideResponse
noncomputable section

theorem expansion {γ p c ρ H : ℝ} (hg : γ ≠ 0)
    (he : -3*p^2 + 2*γ*(ρ+c) = 0) (hv : 2*γ*H = -p) :
    H^2 = (ρ+c)/(6*γ) := by
  have hz : 6*γ ≠ 0 := mul_ne_zero (by norm_num) hg
  apply (eq_div_iff hz).2
  apply mul_left_cancel₀ (show 2*γ ≠ 0 from mul_ne_zero (by norm_num) hg)
  have hsq : (2*γ*H)^2 = (-p)^2 := congrArg (fun r : ℝ => r^2) hv
  linarith

theorem plateau {n₀ n₁ j₀ j₁ : ℝ}
    (same : n₀^2*j₀ = n₁^2*j₁) (zero : j₀=0) (runs : n₁≠0) : j₁=0 := by
  have h : n₁^2*j₁=0 := by rw [← same,zero,mul_zero]
  exact (mul_eq_zero.mp h).resolve_left (pow_ne_zero 2 runs)

theorem calibrated {s b H E c κ : ℝ} (hu : s^2*b = 1)
    (eqn : (s*H)^2 = κ*(E+c)) :
    H^2=b*κ*(E+c) := by
  calc
    H^2 = b*(s*H)^2 := by rw [mul_pow, ← mul_assoc, mul_comm b, hu, one_mul]
    _ = _ := by rw [eqn]; ring

theorem finite_difference {trueSum view measured : ℝ}
    (hb : |view-trueSum| ≤ 6/1000)
    (hm : |measured-view| ≤ 12/1000) :
    (trueSum > 14/100 → measured > 122/1000) ∧
    (trueSum < 7/1000 → measured < 25/1000) := by
  obtain ⟨h1,h2⟩ := abs_le.mp hb
  obtain ⟨h3,h4⟩ := abs_le.mp hm
  constructor <;> intro hp <;> linarith

/-- t is the true transverse area ratio. r,tObs are measured log time and area.
    The estimates allow errors correlated with each other and with the sign. -/
theorem lasting {t tObs r s : ℝ} (ht : 0<t)
    (hs : 34/100 < s) (hs' : s < 347/1000)
    (hclock : |r-s*t| ≤ (66/1000000)*t)
    (hruler : |tObs-t| ≤ (5/100000)*t) :
    |r/tObs-s| < 84/1000000 := by
  obtain ⟨hc1,hc2⟩ := abs_le.mp hclock
  obtain ⟨hr1,hr2⟩ := abs_le.mp hruler
  have he : 0 < tObs := by linarith
  have h1 := mul_le_mul_of_nonneg_left hr1 (show 0 ≤ s by linarith)
  have h2 := mul_le_mul_of_nonneg_left hr2 (show 0 ≤ s by linarith)
  have h3 := mul_lt_mul_of_pos_right hs' ht
  rw [abs_lt]
  constructor
  · rw [lt_sub_iff_add_lt,lt_div_iff₀ he]; linarith
  · rw [sub_lt_iff_lt_add,div_lt_iff₀ he]; linarith

theorem recover_sign {reported slope : ℝ}
    (he : |reported-slope| < 84/1000000)
    (hm : |slope-34592/100000| > 92/1000000) :
    (reported > 34592/100000 ↔ slope > 34592/100000) := by
  obtain ⟨h1,h2⟩ := abs_lt.mp he
  rcases lt_abs.mp hm with hp | hp <;> constructor <;> intro h <;> linarith

#print axioms expansion
#print axioms plateau
#print axioms calibrated
#print axioms finite_difference
#print axioms lasting
#print axioms recover_sign
end
end InsideResponse
