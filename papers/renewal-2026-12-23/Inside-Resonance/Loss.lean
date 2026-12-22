import Mathlib
namespace Loss

variable {K : Type} [Fintype K]

/-- q is the number of pairs for each shift order that remain compatible
throughout their energy group. b counts compatible pairs that lose the shift. -/
theorem identity (n : ℝ) (d q b : K → ℝ) (hn : 0<n)
    (total : ∀ j, (q j+b j)*d j = n^2) :
    let score := (n^2 + ∑ j, q j*(d j/2))/n^3
    let lost := fun j => b j*d j/n^2
    2*n*score + ∑ j, lost j = 2 + (Fintype.card K : ℝ) := by
  dsimp only
  have ht : (∑ j, q j*(d j/2)) * 2 + (∑ j, b j*d j) =
      (Fintype.card K : ℝ) * n^2 := by
    rw [Finset.sum_mul, ← Finset.sum_add_distrib]
    calc
      _ = ∑ _j : K, n^2 := by
        apply Finset.sum_congr rfl
        intro j _
        linarith [total j]
      _ = _ := by simp
  rw [← Finset.sum_div]
  simp_rw [← mul_div_assoc] at ht
  field_simp
  linarith

theorem optimal (n p : ℝ) (lost : K → ℝ) (pos : ∀ j, 0 ≤ lost j)
    (h : 2*n*p + ∑ j, lost j = 2 + (Fintype.card K : ℝ)) :
    2*n*p = 2 + (Fintype.card K : ℝ) ↔ ∀ j, lost j = 0 := by
  have z : (∑ j, lost j) = 0 ↔ ∀ j, lost j = 0 := by
    simpa using Finset.sum_eq_zero_iff_of_nonneg
      (s := Finset.univ) (f := lost) (fun j _ => pos j)
  rw [← z]
  constructor <;> intro h' <;> linarith

theorem eight :
    2*(8:ℝ)*(15/64)+(0+1/2+3/4)=2+3 ∧
    2*(8:ℝ)*(20/64)+(0+0+0)=2+3 := by norm_num

theorem extra :
    2*(7:ℤ)=6+4+4 ∧ ((2:ℤ)%2)≠(3%2) := by decide

end Loss

#print axioms Loss.identity
#print axioms Loss.optimal
#print axioms Loss.eight
#print axioms Loss.extra
