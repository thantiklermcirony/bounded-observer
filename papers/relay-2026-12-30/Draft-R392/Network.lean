import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The finite variational bound and two-site coefficient in the R392 network paper. -/
namespace Network392

theorem oneSlot (p q : ℝ) (hp : 0 < p) (hq : 0 < q) :
    p - q ≤ p * (Real.log p - Real.log q) := by
  have v := Real.log_le_sub_one_of_pos (div_pos hq hp)
  rw [Real.log_div hq.ne' hp.ne'] at v
  have w := mul_le_mul_of_nonneg_left v hp.le
  rw [mul_sub, mul_sub p (q / p), mul_div_cancel₀ _ hp.ne'] at w
  linarith

variable {ι : Type*} [Fintype ι]

theorem information (p q : ι → ℝ)
    (hp : ∀ i, 0 < p i) (hq : ∀ i, 0 < q i)
    (mass : ∑ i, p i = ∑ i, q i) :
    0 ≤ ∑ i, p i * (Real.log (p i) - Real.log (q i)) := by
  have v := Finset.sum_le_sum (s := Finset.univ)
    (fun i _ => oneSlot (p i) (q i) (hp i) (hq i))
  rw [Finset.sum_sub_distrib, mass, sub_self] at v
  exact v

/-- Equal log moments for the affine density imply the exact gap identity.
The two arrays have the same total mass, with unit reference weights. -/
theorem optimal (p q : ι → ℝ)
    (hp : ∀ i, 0 < p i) (hq : ∀ i, 0 < q i)
    (mass : ∑ i, p i = ∑ i, q i)
    (rates : ∑ i, (p i - 1) * (Real.log (p i) - Real.log (q i)) = 0) :
    (∑ i, Real.log (p i)) - ∑ i, Real.log (q i) =
        ∑ i, p i * (Real.log (p i) - Real.log (q i)) ∧
    -(∑ i, Real.log (p i)) ≤ -(∑ i, Real.log (q i)) := by
  have eq : ∑ i, p i * (Real.log (p i) - Real.log (q i)) =
      ∑ i, Real.log (p i) - ∑ i, Real.log (q i) := by
    rw [← Finset.sum_sub_distrib]
    apply sub_eq_zero.mp
    rw [← Finset.sum_sub_distrib, ← rates]
    apply Finset.sum_congr rfl
    intro i _
    ring
  exact ⟨eq.symm, by linarith [information p q hp hq mass]⟩

def weight (a b c x y : ℝ) : ℝ := (1+a*x)*(1+b*y)*(1-c*x*y)

theorem coupling (a b c : ℝ) :
    (weight a b c 1 1 - weight a b c 1 (-1) - weight a b c (-1) 1 +
        weight a b c (-1) (-1) = 0) ↔ c = a*b := by
  unfold weight
  constructor <;> intro h <;> linarith

theorem range (m g W u : ℝ) (nonneg : 0 ≤ m) (price : 2*g ≤ W*m)
    (unit : u*m = 1) : 2*g*u ≤ W := by
  have pos : 0 ≤ u := by
    by_contra! h
    nlinarith [mul_nonpos_of_nonpos_of_nonneg h.le nonneg]
  have z := mul_le_mul_of_nonneg_right price pos
  rw [mul_assoc W, mul_comm m, unit, mul_one] at z
  exact z

end Network392
#print axioms Network392.oneSlot
#print axioms Network392.information
#print axioms Network392.optimal
#print axioms Network392.coupling
#print axioms Network392.range
