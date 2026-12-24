import InsideKernel.Skeleton

namespace BO100.Chance
open InsideKernel.Reconstruction Finset
open scoped ComplexOrder
noncomputable section

variable {ι : Type*} [Fintype ι]

theorem transfer {p x : ι → ℝ} {J : ι → ι} {b : ι → ℝ} {ε : ℝ}
    (geometry : ∀ i, 2*x i = x (J i)+b i)
    (test : ∀ i, |2*p i - p (J i) - b i| ≤ ε) (i : ι) :
    |p i - x i| ≤ ε := by
  obtain ⟨j,_,hj⟩ := exists_max_image univ (fun k => |p k-x k|) ⟨i,mem_univ i⟩
  have mx := hj (J j) (mem_univ _)
  change |p (J j)-x (J j)| ≤ |p j-x j| at mx
  apply le_trans (hj i (mem_univ i))
  have e := abs_le.mp (test j)
  have n := abs_le.mp mx
  rcases le_total (x j) (p j) with h | h
  · rw [abs_of_nonneg (sub_nonneg.mpr h)] at n ⊢
    linarith [geometry j]
  · rw [abs_of_nonpos (sub_nonpos.mpr h)] at n ⊢
    linarith [geometry j]

theorem finite_path (d : ℕ → ℝ) {ε : ℝ} (n : ℕ)
    (step : ∀ i < n, |2*d i - d (i+1)| ≤ ε) (last : |d n| ≤ 1) :
    |d 0| ≤ ε + (1-ε)*(1/2:ℝ)^n := by
  induction n generalizing d with
  | zero => simpa using (show |d 0| ≤ ε + (1-ε)*(1/2:ℝ)^0 by simpa using last)
  | succ n ih =>
    have tail := abs_le.mp (ih (fun i => d (i+1)) (fun i hi => step (i+1) (by omega)) last)
    have a := abs_le.mp (step 0 (by omega))
    simp only [zero_add] at tail a
    rw [pow_succ]
    apply abs_le.mpr
    constructor <;> linarith

variable {M : Type*} [Monoid M] [StarMul M] {W : M → ℂ}

theorem return_range (law : Law W) {e f : M}
    (he : star e * e = e) (hf : star f * f = f) (small : W e = 1) :
    0 ≤ (W (e*f)).re ∧ (W (e*f)).re ≤ 1 := by
  obtain ⟨a,c⟩ := chance_is_a_share law he hf
  rw [small] at c
  exact ⟨(Complex.nonneg_iff.mp a).1, (Complex.le_def.mp c).1⟩

theorem on_web (law : Law W) {e : M} (he : star e * e = e) (small : W e = 1)
    (f : ι → M) (hf : ∀ i, star (f i) * f i = f i)
    {J : ι → ι} {b p : ι → ℝ} {ε : ℝ}
    (geometry : ∀ i, 2*(W (e*f i)).re = (W (e*f (J i))).re+b i)
    (test : ∀ i, |2*p i - p (J i) - b i| ≤ ε) (i : ι) :
    (W (e*f i)).re ∈ Set.Icc (0:ℝ) 1 ∧ |p i - (W (e*f i)).re| ≤ ε :=
  ⟨return_range law he (hf i) small, transfer (x:=fun k => (W (e*f k)).re) geometry test i⟩

theorem certificate {κ : Type*} [Fintype κ]
    (r w : κ → ℝ) (ε X Y : ℝ)
    (bound : ∀ i, |r i| ≤ ε) (witness : X-Y = ∑ i, w i*r i) :
    |X-Y| ≤ (∑ i, |w i|)*ε := by
  rw [witness, sum_mul]
  refine le_trans (abs_sum_le_sum_abs _ _) ?_
  apply sum_le_sum
  intro i _
  rw [abs_mul]
  exact mul_le_mul_of_nonneg_left (bound i) (abs_nonneg _)

#print axioms certificate
#print axioms transfer
#print axioms finite_path
#print axioms return_range
#print axioms on_web
end
end BO100.Chance
