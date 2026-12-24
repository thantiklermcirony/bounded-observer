import Speed
open Polynomial Finset Real
noncomputable section
namespace Speed

theorem binZero (d : ℕ) (p : Polynomial ℝ) (hp : p.natDegree < d) :
    (∑ k ∈ range (d+1), ((d.choose k : ℝ) * (-1)^k * p.eval (k : ℝ))) = 0 := by
  have z := congrFun (Polynomial.fwdDiff_iter_eq_zero_of_degree_lt hp) (0 : ℝ)
  rw [fwdDiff_iter_eq_sum_shift] at z
  simp only [Pi.zero_apply,zsmul_eq_mul,nsmul_eq_mul,mul_one,zero_add] at z
  push_cast at z
  apply mul_left_cancel₀ (show (-1:ℝ)^d ≠ 0 by simp)
  rw [Finset.mul_sum,mul_zero,←z]
  apply Finset.sum_congr rfl
  intro k hk
  have hd : d-k+k=d := Nat.sub_add_cancel (by have := mem_range.mp hk; omega)
  have iden : (-1:ℝ)^d * (-1)^k = (-1)^(d-k) := by
    calc
      _ = ((-1:ℝ)^(d-k) * (-1)^k) * (-1)^k := by rw [←pow_add _ (d-k) k,hd]
      _ = _ := by rw [mul_assoc,←pow_add,←two_mul, pow_mul,neg_one_sq,one_pow,mul_one]
  rw [←iden]
  ring

theorem uniqueSigned (d : ℕ) (u : ℕ → ℝ) (hu : u 0 = 0)
    (hm : ∀ p : Polynomial ℝ, p.natDegree < d → (∑ j ∈ range (d+1),u j * p.eval (j : ℝ)) = 0)
    {k : ℕ} (hk : k ∈ range (d+1)) : u k = 0 := by
  by_cases h0 : k=0
  · rw [h0, hu]
  let s := ((range (d+1)).erase 0).erase k
  let p : Polynomial ℝ := ∏ j ∈ s, (X-C (j:ℝ))
  have ds : s.card < d := by
    have hk' := mem_erase.mpr ⟨h0,hk⟩
    have h : 0 ∈ range (d+1) := by simp
    unfold s
    rw [card_erase_of_mem hk',card_erase_of_mem h,card_range]
    have := mem_range.mp hk
    omega
  have dp : p.natDegree < d := by
    refine lt_of_le_of_lt (Polynomial.natDegree_prod_le s (fun j => X-C (j:ℝ))) ?_
    simp only [Polynomial.natDegree_X_sub_C,Finset.sum_const,smul_eq_mul,mul_one]
    simpa using ds
  have hz := hm p dp
  rw [Finset.sum_eq_single k] at hz
  · have hp : p.eval (k:ℝ) ≠ 0 := by
      unfold p
      rw [Polynomial.eval_prod]
      apply Finset.prod_ne_zero_iff.mpr
      intro j hj
      simp only [eval_sub, eval_X,eval_C]
      exact sub_ne_zero.mpr (by exact_mod_cast (mem_erase.mp hj).1.symm)
    exact (mul_eq_zero.mp hz).resolve_right hp
  · intro j hj hne
    by_cases hj0 : j=0
    · simp [hj0,hu]
    have js : j ∈ s := mem_erase.mpr ⟨hne,mem_erase.mpr ⟨hj0,hj⟩⟩
    unfold p
    rw [Polynomial.eval_prod,Finset.prod_eq_zero js (by simp),mul_zero]
  · exact fun g => (g hk).elim

theorem weights (d : ℕ) (w : ℕ → ℝ) (hw : ∑ j ∈ range (d+1), w j = 1)
    (hm : ∀ p : Polynomial ℝ, p.natDegree < d →
      (∑ j ∈ range (d+1), (w j * (-1)^j * p.eval (j : ℝ))) = 0)
    {k : ℕ} (hk : k ≤ d) : w k = (d.choose k : ℝ) / 2^d := by
  let u : ℕ → ℝ := fun j => w j * (-1)^j - w 0 * ((d.choose j : ℝ) * (-1)^j)
  have h0 : u 0 = 0 := by simp [u]
  have zero (p : Polynomial ℝ) (hp : p.natDegree < d) :
      (∑ j ∈ range (d+1),u j * p.eval (j : ℝ)) = 0 := by
    simp only [u,sub_mul,mul_assoc,Finset.sum_sub_distrib]
    have a := hm p hp
    have b := binZero d p hp
    simp only [mul_assoc] at a b
    rw [a,← Finset.mul_sum,b]
    ring
  have same (j : ℕ) (hj : j ∈ range (d+1)) : w j = w 0 * (d.choose j : ℝ) := by
    have e := uniqueSigned d u h0 zero hj
    unfold u at e
    rw [←mul_assoc,sub_eq_zero] at e
    exact mul_right_cancel₀ (by simp : (-1:ℝ)^j ≠ 0) e
  have ht : (∑ j ∈ range (d+1), (d.choose j : ℝ)) = 2^d := by
    exact_mod_cast Nat.sum_range_choose d
  rw [Finset.sum_congr rfl same,←Finset.mul_sum,ht] at hw
  rw [same k (mem_range.mpr (by omega)),eq_div_iff (by positivity)]
  linear_combination (d.choose k : ℝ) * hw
end Speed
#print axioms Speed.binZero
#print axioms Speed.uniqueSigned
#print axioms Speed.weights
