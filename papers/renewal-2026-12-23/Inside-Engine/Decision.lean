import Mathlib

/-! Restrict any isometric readout to one total-energy subspace. Output rows are
labelled by the proposed answer and a possible unobserved auxiliary index. -/
namespace Decision
variable {ι J K : Type*} [Fintype ι] [Fintype J] [Fintype K]

theorem rowBound (w u : ι → ℂ) (h : ∀ i, ‖u i‖=1) :
    ‖∑ i, w i*u i‖^2 ≤ (Fintype.card ι:ℝ) * ∑ i, ‖w i‖^2 := by
  have b := norm_sum_le (Finset.univ) (fun i => w i*u i)
  simp only [norm_mul,h,mul_one] at b
  have g := pow_le_pow_left₀ (norm_nonneg _) b 2
  apply g.trans
  simpa using Finset.sum_mul_sq_le_sq_mul_sq
    Finset.univ (fun _ : ι => (1:ℝ)) (fun i => ‖w i‖)

theorem success (W : J → K → ι → ℂ) (U : J → ι → ℂ) (h : ∀ j i, ‖U j i‖=1)
    (col : ∀ i, (∑ j, ∑ k, ‖W j k i‖^2) ≤ 1) :
    ∑ j, ∑ k, ‖∑ i, W j k i*U j i‖^2 ≤ (Fintype.card ι:ℝ)^2 := by
  calc
    _ ≤ ∑ j, ∑ k, (Fintype.card ι:ℝ)* ∑ i, ‖W j k i‖^2 := by
      exact Finset.sum_le_sum (fun j _ => Finset.sum_le_sum
        (fun k _ => rowBound (W j k) (U j) (h j)))
    _ = (Fintype.card ι:ℝ)*∑ i, ∑ j, ∑ k, ‖W j k i‖^2 := by
      simp_rw [←Finset.mul_sum]
      have swap : ∀ j, (∑ k, ∑ i, ‖W j k i‖^2) = (∑ i, ∑ k, ‖W j k i‖^2) :=
        fun _ => Finset.sum_comm
      simp_rw [swap]
      rw [Finset.sum_comm]
    _ ≤ (Fintype.card ι:ℝ)*(∑ _ : ι, (1:ℝ)) := by
      exact mul_le_mul_of_nonneg_left (Finset.sum_le_sum (fun i _ => col i)) (by positivity)
    _ = _ := by simp [sq]

theorem matching (W U : J → ι → ℂ) (c : ℂ)
    (h : ∀ j i, W j i * U j i = c)
    (scale : (Fintype.card J:ℝ)*‖c‖^2=1) :
    ∑ j, ‖∑ i, W j i * U j i‖^2 = (Fintype.card ι:ℝ)^2 := by
  simp only [h,Finset.sum_const,Finset.card_univ,nsmul_eq_mul,norm_mul,Complex.norm_natCast,
    mul_pow]
  linear_combination (Fintype.card ι:ℝ)^2 * scale

theorem packed (n : ℝ) (t : ι → ℝ) (pn : 0 < n) (s : ∑ i, t i = n^2)
    (t0 : ∀ i, 0 ≤ t i) (small : ∀ i, t i ≤ n) :
    (∑ i, t i^2)/n^3 ≤ 1 := by
  rw [div_le_iff₀ (by positivity)]
  have v := Finset.sum_le_sum (s:=Finset.univ)
    (fun i _ => mul_le_mul_of_nonneg_left (small i) (t0 i))
  simp only [←Finset.sum_mul,s,←sq] at v
  linarith

end Decision

#print axioms Decision.rowBound
#print axioms Decision.success
#print axioms Decision.matching
#print axioms Decision.packed
