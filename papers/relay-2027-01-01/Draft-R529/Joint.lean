import Mathlib.Analysis.SpecialFunctions.Log.Basic

namespace Inside529.Joint

open Finset

theorem repeatBound (ab aa bb : ℝ) (h : 2*ab ≤ aa+bb) (hb : bb ≤ 1) :
    1-aa ≤ 2*(1-ab) := by linarith

theorem origin (a b : ℝ) (h : 0 ≤ b) (h' : b ≤ 1) :
    a-a^2 ≤ a+b-2*a*b := by nlinarith [sq_nonneg (a-b)]

theorem eigengap (g p r s x : ℝ) (h : g^2 ≤ p)
    (hv : g^2*(1-x^2) ≤ r) (hx : p*x^2 ≤ s) : g^2 ≤ r+s := by
  nlinarith [mul_le_mul_of_nonneg_right h (sq_nonneg x)]

theorem traceCost (p q t c z : ℝ) (hp : 0 ≤ p) (hq : 0 ≤ q)
    (ht' : t ≤ 2)
    (hc : c ≤ p * min t 1 + q*t/2 + z) :
    (p+q)*(2-t) ≤ 4*(p+q-c+z)+|p-q| := by
  rcases le_total t 1 with h|h
  · rw [min_eq_left h] at hc
    nlinarith [mul_nonneg hp (sub_nonneg.mpr h),mul_nonneg hq (sub_nonneg.mpr h),
      le_abs_self (p-q)]
  · rw [min_eq_right h] at hc
    rcases le_total p q with w|w
    · nlinarith [mul_nonneg (sub_nonneg.mpr w) (sub_nonneg.mpr ht'),abs_nonneg (p-q)]
    · nlinarith [mul_nonneg (sub_nonneg.mpr w) (sub_nonneg.mpr h),le_abs_self (p-q)]

theorem single (p q t c z : ℝ) (hp : 0 ≤ p)
    (hc : c ≤ p * min t 1 + q*t/2 + z) :
    p+2*q ≤ (p+q)*t+2*(p+q-c+z) := by
  rcases le_total t 1 with h|h
  · rw [min_eq_left h] at hc
    nlinarith [mul_nonneg hp (sub_nonneg.mpr h)]
  · rw [min_eq_right h] at hc
    nlinarith [mul_nonneg hp (sub_nonneg.mpr h)]

theorem budget {I : Type} [Fintype I] (p b t loss z diff : I → ℝ) (N D V K : ℝ)
    (h : ∀ i, p i*(b i-t i) ≤ 4*(loss i+z i)+diff i)
    (tv : (∑ i, (1/N-p i)*(b i-t i)) ≤ 2*V)
    (base : (∑ i, b i)=K) (price : (∑ i, t i) ≤ D)
    (hn : 0 < N) :
    K-N*(4*((∑ i, loss i)+(∑ i, z i))+(∑ i, diff i)+2*V) ≤ D := by
  have hi := sum_le_sum (s:=univ) (fun i _ => h i)
  simp only [sum_add_distrib,← mul_sum] at hi
  simp only [sub_mul,sum_sub_distrib,← mul_sum,base] at tv
  apply le_trans _ price
  have hx := mul_le_mul_of_nonneg_left (add_le_add tv hi) hn.le
  field_simp at hx
  linarith

end Inside529.Joint

#print axioms Inside529.Joint.repeatBound
#print axioms Inside529.Joint.origin
#print axioms Inside529.Joint.eigengap
#print axioms Inside529.Joint.traceCost
#print axioms Inside529.Joint.single
#print axioms Inside529.Joint.budget
