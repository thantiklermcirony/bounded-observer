import Mathlib
namespace Joint

variable {I : Type} [Fintype I]

/-- P gives joint populations, C the matched block. The implications come
from diagonal changes of sign and a Hadamard on two words of equal weight. -/
structure Readings (p : I → ℝ) (P : I → I → ℝ) (C : I → I → ℂ) : Prop where
  left : ∀ i, ∑ j, P i j = p i
  right : ∀ j, ∑ i, P i j = p j
  total : ∑ i, p i = 1
  phase : ∀ i j k l, i≠j → k≠l → C i j * (P k l : ℂ) = 0
  split : (∀ i j, i≠j → C i j = 0) →
    ∀ i j k l, P i k * P j l = P j k * P i l
  mix : (∀ i j, i≠j → P i j = 0) →
    ∀ i j, C i j * C j i = (p i : ℂ) * p j

theorem product (p : I → ℝ) (P : I → I → ℝ) (C : I → I → ℂ)
    (h : Readings p P C) (dec : ∀ i j, i≠j → C i j = 0) :
    ∀ i j, P i j = p i * p j := by
  intro i j
  have t (b : I) : P i j * p b = P b j * p i := by
    rw [← h.left b, ← h.left i,Finset.mul_sum,Finset.mul_sum]
    exact Finset.sum_congr rfl (fun l _ => h.split dec i b j l)
  calc
    P i j = P i j * ∑ b, p b := by rw [h.total,mul_one]
    _ = (∑ b, P b j)*p i := by
      rw [Finset.mul_sum,Finset.sum_mul]
      exact Finset.sum_congr rfl (fun b _ => t b)
    _ = p i*p j := by rw [h.right,mul_comm]

theorem branches (p : I → ℝ) (P : I → I → ℝ) (C : I → I → ℂ)
    (h : Readings p P C) :
    ((∀ i j, P i j = p i * p j) ∧ ∀ i j, i≠j → C i j = 0) ∨
    ((∀ i j, i≠j → P i j = 0) ∧ ∀ i j, C i j * C j i = (p i : ℂ)*p j) := by
  by_cases dec : ∀ i j, i≠j → C i j = 0
  · exact Or.inl ⟨product p P C h dec,dec⟩
  push Not at dec
  obtain ⟨i,j,ne,nz⟩ := dec
  have z : ∀ k l, k≠l → P k l = 0 := by
    intro k l kl
    exact_mod_cast (mul_eq_zero.mp (h.phase i j k l ne kl)).resolve_left nz
  exact Or.inr ⟨z,h.mix z⟩

omit [Fintype I] in
theorem pure {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    (u : I → E) (i : I) (hi : u i ≠ 0)
    (full : ∀ a b, ‖inner ℂ (u a) (u b)‖ = ‖u a‖ * ‖u b‖) :
    ∀ j, ∃ z : ℂ, u j = z • u i := by
  intro j
  by_cases hj : u j = 0
  · exact ⟨0,by simp [hj]⟩
  obtain ⟨z,hz⟩ := (norm_inner_eq_norm_iff hi hj).mp (full i j)
  exact ⟨z,hz.2⟩

theorem diagonal_test {a b : ℂ} (h : a*b = -(a*b)) : a*b=0 := by
  linear_combination h / 2

theorem hadamard {p q c : ℝ} (h : (p*q+p*q-2*c)/4=0) : c=p*q := by
  linarith

end Joint

#print axioms Joint.product
#print axioms Joint.branches
#print axioms Joint.pure
#print axioms Joint.diagonal_test
#print axioms Joint.hadamard
