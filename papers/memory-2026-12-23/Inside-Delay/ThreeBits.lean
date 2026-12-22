import Mathlib
noncomputable section
namespace ThreeBits

abbrev Word := Fin 4 × Fin 4 × Fin 4

def clash (a b : Fin 4) : ℕ := if a ≠ 0 ∧ b ≠ 0 ∧ a ≠ b then 1 else 0
def anti (v w : Word) :=
  (clash v.1 w.1 + clash v.2.1 w.2.1 + clash v.2.2 w.2.2) % 2

def allowed (w : Word) :=
  (w.1 = 0 ∨ w.2.1 = 0 ∨ w.2.2 = 0) ∧ w ≠ (0,0,0)
instance (w : Word) : Decidable (allowed w) := by unfold allowed; infer_instance

def controls : List Word :=
  [(1,0,0),(2,0,0),(0,1,0),(0,2,0),(0,0,1),(0,0,2)]

def count (w : Word) :=
   6 * anti w (3,3,3) + (controls.map (anti w)).sum

theorem floor : ∀ w : Word, allowed w → 2 ≤ count w := by decide

theorem attained : allowed (3,0,0) ∧ count (3,0,0) = 2 := by decide

theorem transverse : ∀ v ∈ controls, anti v (3,3,3) = 1 := by
  intro v hv
  simp [controls] at hv
  rcases hv with h | h | h | h | h | h <;> subst v <;> decide

/-- Lower bound on the diagonal form after averaging opposite controls.
    The Pauli reduction to this form is proved separately in the paper. -/
theorem separation (c : Word → ℝ) (b : ℝ) (s : Finset Word)
    (ok : ∀ w ∈ s, allowed w) :
    (b^2 + ∑ w ∈ s, c w ^ 2) / 3 ≤
      b^2 + ∑ w ∈ s, ((count w : ℝ) / 6) * c w ^ 2 := by
  have h : (∑ w ∈ s, c w ^ 2) / 3 ≤ ∑ w ∈ s, ((count w : ℝ)/6)*c w^2 := by
    rw [Finset.sum_div]
    apply Finset.sum_le_sum
    intro w hw
    have z : (2:ℝ) ≤ (count w : ℝ) := by exact_mod_cast floor w (ok w hw)
    nlinarith [mul_le_mul_of_nonneg_right z (sq_nonneg (c w))]
  linarith [sq_nonneg b]

theorem reverse (a b : ℝ) : ((a+b)^2+(a-b)^2)/2 = a^2+b^2 := by ring

/-- An adversary may hide arbitrarily much energy in a rare sector. -/
theorem rare {e a : ℝ} (he : 0 ≤ e) : e * (a^2 / (1+a^2)) ≤ e := by
  exact mul_le_of_le_one_right he ((div_le_one (by positivity)).mpr (by linarith))

end ThreeBits

#print axioms ThreeBits.floor
#print axioms ThreeBits.attained
#print axioms ThreeBits.transverse
#print axioms ThreeBits.separation
#print axioms ThreeBits.reverse
#print axioms ThreeBits.rare
