import Mathlib
namespace Network
open Finset

/-- The coefficient multiplying the pole from 1+z+...+z^(D-1). -/
theorem pole (z l d b : ℂ) (hz : z ≠ 0) (hp : 1+z ≠ 0)
    (hm : 1-z ≠ 0) (hl : l ≠ 0) (hd : d ≠ 0) :
    -(b*l*z/(1+z)^2) * (1+z⁻¹) / (d*l/(1-z)) = -(b/d)*((1-z)/(1+z)) := by
  field_simp
  ring

/-- Strictly negative imaginary contributions cannot cancel. -/
theorem no_cancel {ι : Type*} (s : Finset ι) (w a d t : ι → ℝ) (ne : s.Nonempty)
    (hw : ∀ i ∈ s, 0 < w i) (ha : ∀ i ∈ s, 0 < a i)
    (hd : ∀ i ∈ s, 0 < d i) (ht : ∀ i ∈ s, 0 < t i) :
    (∑ i ∈ s, -(w i * a i / d i) * t i) ≠ 0 := by
  apply ne_of_lt
  exact sum_neg (fun i h => mul_neg_of_neg_of_pos
    (neg_neg_of_pos (div_pos (mul_pos (hw i h) (ha i h)) (hd i h))) (ht i h)) ne

theorem no_extra_strings {ι : Type*} (s : Finset ι) (p x : ι → ℝ)
    (hp : ∀ i ∈ s, 0 < p i) (v : ℝ) (hv : v = 1)
    (eq : v/2 + ∑ i ∈ s, p i * (x i)^2 = 1/2) (i : ι) (hi : i ∈ s) :
    x i = 0 := by
  have h := single_le_sum (f := fun j => p j * (x j)^2)
    (fun j hj => mul_nonneg (hp j hj).le (sq_nonneg _)) hi
  have hle : p i * (x i)^2 ≤ 0 := by linarith
  exact sq_eq_zero_iff.mp (le_antisymm (nonpos_of_mul_nonpos_right hle (hp i hi)) (sq_nonneg _))

theorem singleton (x y : ℂ) (hx : x ≠ 0) (h : x*y+y*x = 0) : y = 0 := by
  have h' : 2*(x*y)=0 := by linear_combination h
  exact (mul_eq_zero.mp ((mul_eq_zero.mp h').resolve_left (by norm_num))).resolve_left hx

theorem mismatch (a b s t m n : ℝ) (ha : a ≤ 1/2) (hb : b ≤ 1/2)
    (hs : 0 < s) (ht : 0 < t)
    (left : (m-1+a)*s = (n-b)*t) (right : (n-1+b)*t = (m-a)*s) :
    a = 1/2 ∧ b = 1/2 := by
  have sum : (1-2*a)*s + (1-2*b)*t = 0 := by linarith
  have z1 := mul_nonneg (show 0 ≤ 1-2*a by linarith) hs.le
  have z2 := mul_nonneg (show 0 ≤ 1-2*b by linarith) ht.le
  constructor
  · by_contra ne
    have h := mul_pos (show 0 < 1-2*a by linarith [lt_of_le_of_ne ha ne]) hs
    linarith
  · by_contra ne
    have h := mul_pos (show 0 < 1-2*b by linarith [lt_of_le_of_ne hb ne]) ht
    linarith

theorem aggregate (m w p a c k : ℝ) (hw : 0 < w) (hk : 0 < k)
    (hp : 0 < p) (hp' : p < 1) (ha : a ≤ 1/2)
    (upper : c ≤ (m-1+(1+p)*k*a)*w)
    (lower : (m-1+k)*w ≤ c) : False := by
  have h : (1+p)*a < 1 := by nlinarith
  have z := mul_lt_mul_of_pos_right h (mul_pos hk hw)
  linarith

end Network
#print axioms Network.pole
#print axioms Network.no_cancel
#print axioms Network.no_extra_strings
#print axioms Network.singleton
#print axioms Network.mismatch
#print axioms Network.aggregate
