import Mathlib
import ClockLaw
namespace Reader

theorem difference (n r q : ℝ) (hn : 0 < n) :
    r^2/n^3-(r/n^2)*((1-q)*(r/n)) = r^2*q/n^3 := by
  field_simp
  ring

theorem record {ι : Type*} [Fintype ι] (n : ℝ) (hn : 0 < n) (r a : ι → ℝ) :
    (∑ s, r s^2)/n^3 - (∑ s, r s/n^2*((1-a s^2)*(r s/n))) =
      (∑ s, r s^2*a s^2)/n^3 := by
  rw [Finset.sum_div,Finset.sum_div,←Finset.sum_sub_distrib]
  exact Finset.sum_congr rfl (fun i _ => difference n (r i) (a i^2) hn)

theorem forcedLoss {ι : Type*} [Fintype ι] (r a : ι → ℝ) (A B : ℝ)
    (hr : ∀ i, 0 < r i)
    (bound : ∀ i, |a i| ≤ A / r i + B) :
    ∑ i, r i^2*a i^2 ≤ (Fintype.card ι:ℝ)*A^2 +
        2*A*B*(∑ i, r i) + B^2*(∑ i, r i^2) := by
  calc
    _ ≤ ∑ i, (A^2 + 2*A*B*r i + B^2*r i^2) := by
      apply Finset.sum_le_sum
      intro i _
      have h := mul_le_mul_of_nonneg_left (bound i) (hr i).le
      rw [mul_add, mul_div_cancel₀ _ (hr i).ne'] at h
      have u := pow_le_pow_left₀ (mul_nonneg (hr i).le (abs_nonneg (a i))) h 2
      rw [mul_pow,sq_abs] at u
      linarith
    _ = _ := by
      simp [Finset.sum_add_distrib,←Finset.mul_sum]

theorem approximate (res moving tail diff n r L : ℝ)
    (n0 : 0 < n) (r0 : 0 < r) (len : 0 < L)
    (h : |res| ≤ 2*n/(Real.pi*r*(L/8)))
    (g : |moving-res| ≤ tail + diff) :
    |moving| ≤ 16*n/(3*L)/r + (tail+diff) := by
  have aux : 2*n/(Real.pi*r*(L/8)) ≤ 16*n/(3*L)/r := by
    field_simp
    nlinarith [Real.pi_gt_three]
  have t := abs_add_le (moving-res) res
  rw [sub_add_cancel] at t
  linarith

theorem tailFactor : 3 * 64^258 * 1000000 < Nat.factorial 258 := by
  decide +kernel

theorem allowance (t : ℝ) (u : t ≤ 32) : 1/1000000 + 4*(t+1)/8192 ≤ 1/60 := by
  linarith

theorem certified (p : ℝ)
    (h : (43/64-p)*8^3 ≤ 15*(1/3)^2+2*(1/3)*(1/60)*64+(1/60)^2*344) :
    2/3 < p := by linarith

theorem internalEight (a : ℕ → ℤ) (inc : StrictMono a) (prim : Selection.Primitive a 8)
    (symm : a 7+a 0= -1) (p : ℝ) (upper : p ≤ ClockLaw.probability a 8)
    (lower : 2/3 ≤ p) : ∀ j < 8, 2*a j+1=2*(j:ℤ)+1-8 := by
  have h := ClockLaw.chooseSpectrum a inc 8 (by decide) prim symm p upper
    (by norm_num [ClockLaw.limit]; linarith)
  simpa using h

end Reader

#print axioms Reader.difference
#print axioms Reader.record
#print axioms Reader.forcedLoss
#print axioms Reader.approximate
#print axioms Reader.tailFactor
#print axioms Reader.allowance
#print axioms Reader.certified
#print axioms Reader.internalEight
