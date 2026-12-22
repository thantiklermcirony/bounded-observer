import Mathlib
namespace Purity
variable {ι κ : Type*} [Fintype ι] [Fintype κ]

theorem concentration (q : ι → ℝ) (h : ∀ j, 0 ≤ q j) (s : ∑ j, q j = 1)
    (i : ι) (mx : ∀ j, q j ≤ q i) : (∑ j, q j^2) ≤ q i := by
  calc
    _ ≤ ∑ j, q j * q i := by
      apply Finset.sum_le_sum
      intro j _
      rw [sq]
      exact mul_le_mul_of_nonneg_left (mx j) (h j)
    _ = _ := by rw [←Finset.sum_mul,s,one_mul]

theorem unique (q : ι → ℝ) (h : ∀ j, 0 ≤ q j) (s : ∑ j, q j=1)
    (i : ι) (mx : ∀ j, q j ≤ q i) (u : ∑ j, q j^2=1) :
    q i=1 ∧ ∀ j, j ≠ i → q j = 0 := by
  have hi : q i ≤ 1 := by
    rw [←s]; exact Finset.single_le_sum (f:=q) (fun j _ => h j) (Finset.mem_univ i)
  have v := concentration q h s i mx
  have eq : q i=1 := by linarith
  refine ⟨eq, ?_⟩
  intro j hj
  classical
  have hs : ∑ k ∈ Finset.univ.erase i, q k = 0 := by
    rw [Finset.sum_erase_eq_sub (Finset.mem_univ i),s,eq,sub_self]
  have k := Finset.single_le_sum (s:=Finset.univ.erase i) (f:=q) (fun x _ => h x)
    (Finset.mem_erase.mpr ⟨hj,Finset.mem_univ _⟩)
  linarith [h j]

theorem mass (q : κ → ι → ℝ) (h : ∀ i j, 0 ≤ q i j) (s : ∀ i, ∑ j, q i j=1)
    (pick : κ → ι) (mx : ∀ i j, q i j ≤ q i (pick i)) :
    ∑ i, (1-q i (pick i)) ≤ ∑ i, (1-∑ j, q i j^2) := by
  exact Finset.sum_le_sum (fun i _ => sub_le_sub_left
    (concentration (q i) (h i) (s i) (pick i) (mx i)) 1)

theorem fidelity (p : ι → ℝ) (h : ∀ i, 0 ≤ p i) (s : ∀ i, p i ≤ 1) :
    ∑ i, p i ≤ ∑ i, Real.sqrt (p i) := by
  apply Finset.sum_le_sum
  intro i _
  exact Real.le_sqrt (h i) (h i) |>.mpr (by nlinarith [h i,s i])

theorem pairError (ε a : ℝ) (pos : 0 ≤ ε) (le : ε ≤ 1) (b : 1-ε ≤ a) :
    Real.sqrt (1-a^4) ≤ 2*Real.sqrt ε := by
  have c := pow_le_pow_left₀ (by linarith : 0 ≤ 1-ε) b 4
  have d : 1-4*ε ≤ (1-ε)^4 := by
    have e : 0 ≤ ε^2*((ε-2)^2+2) := by positivity
    linarith
  rw [Real.sqrt_le_iff]
  refine ⟨by positivity, ?_⟩
  rw [mul_pow,Real.sq_sqrt pos]; linarith

end Purity

#print axioms Purity.concentration
#print axioms Purity.unique
#print axioms Purity.mass
#print axioms Purity.fidelity
#print axioms Purity.pairError
