import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-! A source gap at every order and a classifier with an explicit margin. -/
namespace Joint479

variable {ι κ : Type*} [Fintype ι] [Fintype κ]

theorem high_upper (x : ι → ℝ) (n : ℕ)
    (hx : ∀ i, 0 ≤ x i) (cap : ∀ i, x i ≤ 221/1000)
    (total : ∑ i, x i ^ 2 ≤ 174/1000) :
    ∑ i, x i ^ (n+2) ≤ (221/1000 : ℝ)^n * (174/1000) := by
  calc
    _ ≤ ∑ i, (221/1000 : ℝ)^n * (x i ^ 2) := by
      apply Finset.sum_le_sum
      intro i _
      rw [pow_add]
      exact mul_le_mul_of_nonneg_right (pow_le_pow_left₀ (hx i) (cap i) n) (sq_nonneg _)
    _ ≤ _ := by
      rw [← Finset.mul_sum]
      exact mul_le_mul_of_nonneg_left total (by positivity)

theorem high_lower (x : κ → ℝ) (n : ℕ) (s : Finset κ)
    (hx : ∀ i, 0 ≤ x i) (count : s.card = 4)
    (floor : ∀ i ∈ s, 221/1000 ≤ x i) :
    4*(221/1000 : ℝ)^(n+2) ≤ ∑ i, x i ^ (n+2) := by
  calc
    _ = ∑ _i ∈ s, (221/1000 : ℝ)^(n+2) := by simp [count]
    _ ≤ ∑ i ∈ s, x i ^ (n+2) := by
      exact Finset.sum_le_sum (fun i hi => pow_le_pow_left₀ (by norm_num) (floor i hi) _)
    _ ≤ _ := Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ _)
                (fun i _ _ => pow_nonneg (hx i) _)

theorem source_gap (x : ι → ℝ) (y : κ → ℝ) (n : ℕ) (s : Finset κ)
    (hx : ∀ i, 0 ≤ x i) (cap : ∀ i, x i ≤ 221/1000)
    (total : ∑ i, x i ^ 2 ≤ 174/1000)
    (hy : ∀ i, 0 ≤ y i) (count : s.card = 4)
    (floor : ∀ i ∈ s, 221/1000 ≤ y i) :
    (21/1000 : ℝ)*(221/1000)^n <
      (∑ i, y i ^ (n+2)) - ∑ i, x i ^ (n+2) := by
  have lo := high_lower y n s hy count floor
  rw [pow_add] at lo
  have hi := high_upper x n hx cap total
  have pos : 0 < (221/1000 : ℝ)^n := by positivity
  linarith

theorem inversion (x y z p q : ℝ) (gap : x < y)
    (a : z = p*x + (1-p)*y) (b : z = q*x + (1-q)*y) : p = q := by
  have h : (p-q)*(x-y)=0 := by linarith
  exact sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_right (sub_ne_zero.mpr gap.ne))

theorem signs (a b s t : ℝ) :
    (a*s-b*t)^2 + (a*t+b*s)^2 = (a^2+b^2)*(s^2+t^2) := by ring

theorem triple (a b c d e f : ℝ) :
    (a*b-d*e)*c + (a*e+d*b)*f =
      a*b*c + (a*e*f+d*b*f-d*e*c) := by ring

theorem phases :
    153^2+104^2=(185:ℕ)^2 ∧ 99^2+20^2=(101:ℕ)^2 ∧ 4^2+3^2=(5:ℕ)^2 := by
  norm_num

theorem classify (a b μ x : ℝ) (dist : 43/10000 < |a-b|)
    (bias : |μ-a| ≤ 15/100000) (noise : |x-μ| ≤ 2/1000) :
    |x-a| < |x-b| := by
  have h := abs_sub_le x μ a
  have k := abs_sub_le a x b
  rw [abs_sub_comm a x] at k
  linarith

theorem sample_exponent :
    (6000000:ℚ)*(2/1000)^2/2 = 12 ∧ 6000000*3 = (18000000:ℕ) := by norm_num

end Joint479

#print axioms Joint479.high_upper
#print axioms Joint479.high_lower
#print axioms Joint479.source_gap
#print axioms Joint479.inversion
#print axioms Joint479.signs
#print axioms Joint479.triple
#print axioms Joint479.phases
#print axioms Joint479.classify
#print axioms Joint479.sample_exponent
