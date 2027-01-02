import Mathlib

namespace ReaderStrain

/-- Subtracting the mean amplitude before the two commutator bounds. -/
theorem weylBound (a w p : ℝ) (ha : 0 ≤ a) (hp : 0 ≤ p)
    (h : a * w ≤ 2 * Real.sqrt p * Real.sqrt (1 - w ^ 2))
    (hw : 0 ≤ w) (hw1 : w ≤ 1) :
    (a ^ 2 + 4 * p) * w ^ 2 ≤ 4 * p := by
  have h1 : 0 ≤ 1 - w ^ 2 := by nlinarith
  have sq := pow_le_pow_left₀ (mul_nonneg ha hw) h 2
  rw [mul_pow (2 * _), mul_pow 2, Real.sq_sqrt hp, Real.sq_sqrt h1] at sq
  nlinarith

/-- Per placement, needed to average complementary quadratures. -/
theorem supportLine (u v s : ℝ) (hu : 0 ≤ u) (h : 1 ≤ u*v) :
    2*s ≤ s^2 * u + v := by
  have p : 0 < u := lt_of_le_of_ne hu (by intro he; rw [← he] at h; norm_num at h)
  apply le_of_mul_le_mul_left _ p
  nlinarith [sq_nonneg (s*u-1)]

theorem budget {ι : Type*} (S : Finset ι) (u v : ι → ℝ) (t s : ℝ)
    (hu : ∀ i ∈ S, 0 ≤ u i) (h : ∀ i ∈ S, 1 ≤ u i*v i)
    (he : (∑ i ∈ S, u i) + (∑ i ∈ S, v i) ≤ 2*t*S.card)
    (hs : 1 < s) (cap : 0 ≤ s^2 - 2*t*s + 1) :
    (∑ i ∈ S, v i) ≤ s*S.card := by
  have l : (∑ _i ∈ S, 2*s) ≤ ∑ i ∈ S, (s^2 * u i + v i) :=
    Finset.sum_le_sum fun i hi => supportLine _ _ _ (hu i hi) (h i hi)
  rw [Finset.sum_const, nsmul_eq_mul, Finset.sum_add_distrib, ← Finset.mul_sum] at l
  have hc := mul_nonneg cap (mul_nonneg (by linarith : 0 ≤ s) (by positivity : (0 : ℝ) ≤ S.card))
  apply le_of_mul_le_mul_left _ (show 0 < s^2 - 1 by nlinarith)
  linarith [mul_le_mul_of_nonneg_left he (sq_nonneg s)]

theorem firstCap : (0 : ℝ) ≤ (521/100)^2 - 2*(27/10)*(521/100)+1 := by norm_num

theorem secondCap : (0 : ℝ) ≤ (121/10)^2 - 2*(121/20)*(121/10)+1 := by norm_num

/-- A common bad placement exists regardless of nonstationarity. -/
theorem choosePlacement {ι : Type*} (S : Finset ι) (h : S.Nonempty)
    (q : ι → ℝ) (s : ℝ) (bound : ∑ i ∈ S, q i ≤ s*S.card) :
    ∃ i ∈ S, q i ≤ s := by
  by_contra! hh
  have l : (∑ _i ∈ S, s) < ∑ i ∈ S, q i := Finset.sum_lt_sum_of_nonempty h hh
  rw [Finset.sum_const,nsmul_eq_mul] at l
  linarith

theorem tangent (x a w : ℝ) (hx : 0 ≤ x) (ha : 0 < a)
    (h : (x+a)*w^2 ≤ x) : (1+a)^2*w^2 ≤ a*x+1 := by
  apply le_of_mul_le_mul_left _ (add_pos_of_nonneg_of_pos hx ha)
  linarith [mul_le_mul_of_nonneg_left h (sq_nonneg (1+a)), mul_nonneg ha.le (sq_nonneg (x-1))]

theorem meanOverlap {ι : Type*} (S : Finset ι) (x w : ι → ℝ) (a : ℝ)
    (hx : ∀ i ∈ S, 0 ≤ x i) (ha : 0 < a)
    (h : ∀ i ∈ S, (x i+a)*(w i)^2 ≤ x i) (cap : ∑ i ∈ S, x i ≤ (S.card:ℝ)) :
    (1+a)*(∑ i ∈ S, w i)^2 ≤ (S.card:ℝ)^2 := by
  have l : (∑ i ∈ S, (1+a)^2*(w i)^2) ≤ ∑ i ∈ S, (a*x i+1) :=
    Finset.sum_le_sum fun i hi => tangent _ _ _ (hx i hi) ha (h i hi)
  rw [← Finset.mul_sum, Finset.sum_add_distrib, ← Finset.mul_sum, Finset.sum_const, nsmul_eq_mul] at l
  have b : (1+a)*(∑ i ∈ S, (w i)^2) ≤ (S.card:ℝ) := by
    apply le_of_mul_le_mul_left _ (show 0 < 1+a by linarith)
    linarith [mul_le_mul_of_nonneg_left cap ha.le]
  have cs := Finset.sum_mul_sq_le_sq_mul_sq S (fun _ => (1:ℝ)) w
  simp only [one_mul,one_pow,Finset.sum_const,nsmul_eq_mul,mul_one] at cs
  linarith [mul_le_mul_of_nonneg_left b (show (0:ℝ) ≤ S.card by positivity),
            mul_le_mul_of_nonneg_left cs (show 0 ≤ 1+a by linarith)]

/-- Match the zero-velocity compression potential beyond its Taylor domain. -/
theorem compression (s : ℝ) (h : 1+s ≠ 0) :
    (1/(1+s)-3/8)^2 - (1-3/8:ℝ)^2 + 5/4*s =
      s^2 * (5/4/(1+s) + 1/(1+s)^2) := by
  field_simp
  ring

/-- Exact symmetric energy correction at fixed material label. -/
theorem averageCompression (s : ℝ) (hp : 1+s ≠ 0) (hm : 1-s ≠ 0) (h : 1-s^2 ≠ 0) :
    ((1/(1+s)-3/8)^2+(1/(1-s)-3/8)^2-2*(1-3/8:ℝ)^2)/2 - 9/4*s^2 =
      s^4 * (5/4/(1-s^2) + (3-s^2)/(1-s^2)^2) := by
  field_simp
  ring

end ReaderStrain

#print axioms ReaderStrain.weylBound
#print axioms ReaderStrain.supportLine
#print axioms ReaderStrain.budget
#print axioms ReaderStrain.firstCap
#print axioms ReaderStrain.secondCap
#print axioms ReaderStrain.choosePlacement
#print axioms ReaderStrain.tangent
#print axioms ReaderStrain.meanOverlap
#print axioms ReaderStrain.compression
#print axioms ReaderStrain.averageCompression
