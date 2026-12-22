import FitNodes
import PeriodCut
noncomputable section
open Real TrigFit NodeAverage LapPrice PeriodCut
namespace Coefficients
variable {k : ℕ} {t : ℝ}

theorem centered (hk : 0 < k) : ∑ j : Fin k, node k j = 0 := by
  have e := congrArg (Nat.cast : ℕ → ℝ) (Finset.sum_range_id_mul_two k)
  rw [Nat.cast_mul,Nat.cast_mul,Nat.cast_sub hk,Nat.cast_one,Nat.cast_two,Nat.cast_sum,
    ← Fin.sum_univ_eq_sum_range (fun j : ℕ => (j:ℝ))] at e
  unfold node
  rw [← Finset.sum_div,← Finset.sum_mul,Finset.sum_sub_distrib,Finset.sum_add_distrib,
    ← Finset.mul_sum]
  simp only [Finset.sum_const,Finset.card_univ,Fintype.card_fin,nsmul_eq_mul,mul_one]
  rw [show 2 * (∑ j : Fin k, (j.val:ℝ)) + k - k*k = 0 by linarith]
  simp

theorem total (hk : 0 < k) (ht : 0 < t) :
    (∑ j : Fin k, exp (-(1/t)*node k j)) = exp (price k t) := by
  rw [price,exp_log (div_pos (sinh_pos_iff.mpr (by positivity))
    (sinh_pos_iff.mpr (by positivity))),← centeredSum hk ht,
    ← Fin.sum_univ_eq_sum_range (fun j : ℕ => exp (-(((2:ℝ)*j+1-k)*π/((k:ℝ)*t))))]
  refine Finset.sum_congr rfl fun i _ => ?_
  unfold node
  congr 1
  ring

theorem coefficients (hk : 0 < k) (ht : 0 < t) {p : Table k}
    (hp : ∀ j, value p (node k j) = exp (-(1/t) * node k j) ∧
      slope p (node k j) = -(1/t) * exp (-(1/t) * node k j)) :
    re p 0 = A k t ∧ im p 0 = -(1/t) * A k t := by
  have z : (∑ j, (re p 0 + wave k (re p) (im p) (node k j))) = k * re p 0 :=
    sum_nodes k _ _ _
  have z' : ∑ j, slope p (node k j) = k * im p 0 := sum_nodes k _ _ _
  have u : (∑ j, value p (node k j)) = k * re p 0 := by
    unfold value
    rw [Finset.sum_add_distrib,Finset.sum_add_distrib,← Finset.mul_sum,centered hk,mul_zero,add_zero]
    rwa [Finset.sum_add_distrib] at z
  simp only [(fun j => (hp j).1),total hk ht] at u
  simp only [(fun j => (hp j).2),← Finset.mul_sum,total hk ht] at z'
  unfold A
  constructor
  · exact (eq_div_iff (by positivity)).mpr (by linarith)
  · rw [← mul_div_assoc]
    exact (eq_div_iff (by positivity)).mpr (by linarith)

end Coefficients

#print axioms Coefficients.centered
#print axioms Coefficients.total
#print axioms Coefficients.coefficients
