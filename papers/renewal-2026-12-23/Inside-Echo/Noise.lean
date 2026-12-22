import Mathlib

/-! Scalar certificates. Squared norms and inner products are real numbers. -/
namespace Noise

theorem defect (a b u δ v : ℝ) (expand : v = a + b + 2*u) (contract : v ≤ 2*δ) :
    (a+b)/2 ≤ δ-u := by linarith

theorem nonnegativeScore (a b u δ v : ℝ) (expand : v = a + b + 2*u) (contract : v ≤ 2*δ)
    (cs : 2*u ≤ a+b) : δ/2 ≤ δ-u := by linarith

theorem combined {ι : Type*} [Fintype ι] (rev : Equiv.Perm ι) (a signal : ι → ℝ) (ε : ℝ)
    (h : ∀ i, (a i + a (rev i))/2 ≤ ε - signal i) :
    ∑ i, a i ≤ ∑ i, (ε - signal i) := by
  have hs := Finset.sum_le_sum (s:=Finset.univ) (fun i _ => h i)
  rw [←Finset.sum_div, Finset.sum_add_distrib, Equiv.sum_comp rev] at hs
  linarith

theorem wordError (t total n err η : ℝ) (n0 : 0 ≤ n)
    (a : |err| ≤ 2*t) (b : t^2 ≤ n*total) (c : total ≤ 2*n*η) :
    err^2 ≤ 8*n^2*η := by
  have h := pow_le_pow_left₀ (abs_nonneg _) a 2
  rw [sq_abs] at h
  nlinarith [mul_le_mul_of_nonneg_left c n0]

theorem gramBound (N dim off S : ℝ) (n0 : 0 < N)
    (lower : N^2 ≤ dim^2*S) (upper : S ≤ N + N*(N-1)*off) :
    N ≤ dim^2*(1+(N-1)*off) := by
  have h := lower.trans (mul_le_mul_of_nonneg_left upper (sq_nonneg dim))
  apply le_of_mul_le_mul_left _ n0
  linarith

theorem delay (steps δ dist : ℝ)
    (h : dist^2 ≤ (2*steps*Real.sqrt (2*δ))^2) (e : 0 ≤ δ) :
    dist^2 ≤ 8*steps^2*δ := by
  rw [mul_pow, Real.sq_sqrt (by linarith : 0 ≤ 2*δ)] at h
  linarith

theorem recovered (p a signal ε steps dist : ℝ)
    (slot : a ≤ ε - signal) (gap : dist^2 ≤ 8*steps^2*ε)
    (law : 2*p-1 = 1 - a - dist^2/2) :
    1 - ((1+4*steps^2)*ε - signal)/2 ≤ p := by linarith

theorem halfPercent (p a signal ε dist : ℝ)
    (slot : a ≤ ε - signal) (gap : dist^2 ≤ 8*ε)
    (law : 2*p-1 = 1 - a - dist^2/2) (he : ε ≤ 1/1000) (hs : -1/200 ≤ signal) :
    995/1000 ≤ p := by linarith

end Noise

#print axioms Noise.defect
#print axioms Noise.nonnegativeScore
#print axioms Noise.combined
#print axioms Noise.wordError
#print axioms Noise.gramBound
#print axioms Noise.delay
#print axioms Noise.recovered
#print axioms Noise.halfPercent
