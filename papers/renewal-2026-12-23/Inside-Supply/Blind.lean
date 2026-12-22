import Readout
noncomputable section
open Finset Capacity
namespace Blind
variable {X Z : Type} [Fintype X] [Fintype Z]

/-- Averaging unknown source arrangements erases their advantage. -/
theorem average (p : Z → X → ℝ) (a : Z → ℝ) (g e : X → ℝ)
    (mix : ∀ i, ∑ z, a z * p z i = g i) :
    (∑ z, a z * power (p z) e) = power g e := by
  unfold power
  simp only [Finset.mul_sum, ← mul_assoc]
  rw [sum_comm]
  exact sum_congr rfl (fun i _ => by rw [← Finset.sum_mul,mix])

theorem worst [Nonempty Z] (p : Z → X → ℝ) (a : Z → ℝ) (g e : X → ℝ)
    (mix : ∀ i, ∑ z, a z * p z i = g i)
    (pos : ∀ z, 0 < a z) (unit : ∑ z, a z = 1) :
    ∃ z, power (p z) e ≤ power g e := by
  by_contra! h
  have hh : (∑ z, a z * power g e) < ∑ z, a z * power (p z) e :=
    sum_lt_sum_of_nonempty univ_nonempty (fun z _ => mul_lt_mul_of_pos_left (h z) (pos z))
  rw [← sum_mul,unit,one_mul,average p a g e mix] at hh
  exact (lt_irrefl _ hh)

/-- A source-dependent label selects one of a finite menu of fixed tests. -/
theorem advice {J : Type} [Fintype J] (p : Z → X → ℝ) (a : Z → ℝ) (g : X → ℝ)
    (E : J → X → ℝ) (pick : Z → J) (m : ℕ)
    (mix : ∀ i, ∑ z, a z * p z i = g i)
    (pos : ∀ z, 0 ≤ a z) (nonneg : ∀ z i, 0 ≤ p z i)
    (ok : ∀ j i, 0 ≤ E j i) (cost : ∀ j, power g (E j) = 1 / 2^m) :
    (∑ z, a z * power (p z) (E (pick z))) ≤ (Fintype.card J : ℝ) * (1 / 2^m) := by
  calc
    _ ≤ ∑ z, ∑ j, a z * power (p z) (E j) := by
      apply sum_le_sum
      intro z _
      exact single_le_sum (f := fun j => a z * power (p z) (E j))
        (fun j _ => mul_nonneg (pos _) (sum_nonneg (fun i _ => mul_nonneg (nonneg z i) (ok j i))))
        (mem_univ (pick z))
    _ = _ := by
      rw [sum_comm]
      simp only [average p a g _ mix,cost,sum_const,card_univ,nsmul_eq_mul]

theorem shifts [AddCommGroup X] (p : X → ℝ) (unit : ∑ x, p x = 1) (i : X) :
    ∑ z, (1 / (Fintype.card X : ℝ)) * p (z + i) = 1 / (Fintype.card X : ℝ) := by
  rw [← Finset.mul_sum, show ∑ z, p (z+i) = ∑ z, p z from
    Equiv.sum_comp (Equiv.addRight i) p, unit, mul_one]

end Blind

#print axioms Blind.average
#print axioms Blind.worst
#print axioms Blind.advice
#print axioms Blind.shifts
