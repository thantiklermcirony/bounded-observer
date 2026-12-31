import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-! A finite clock filter isolates one chosen character. -/
namespace Recovery478

variable {ι J K : Type*} [Fintype ι] [Fintype J] [Fintype K]

theorem isolate (a v : ι → ℂ) (b : J → ℂ) (phase : ι → J → ℂ)
    [DecidableEq ι] (i₀ : ι)
    (cal : ∀ i, a i * (∑ j, b j * phase i j) = if i=i₀ then 1 else 0) :
    ∑ j, b j * (∑ i, a i * v i * phase i j) = v i₀ := by
  simp_rw [Finset.mul_sum]
  rw [Finset.sum_comm]
  have h : ∀ i j, b j * (a i * v i * phase i j) = v i * (a i * (b j * phase i j)) :=
    fun i j => by ring
  simp_rw [h,← Finset.mul_sum,cal]
  simp

theorem no_offset (r : ι → K → ℤ) (rows : ι → ℤ) (start : K → ℤ) :
    ∑ i, rows i * (∑ k, r i k * start k) =
    ∑ k, (∑ i, rows i * r i k) * start k := by
  simp_rw [Finset.mul_sum, Finset.sum_mul,mul_assoc]
  rw [Finset.sum_comm]

omit [Fintype K] in
theorem difference (r s : ι → K → ℤ) (f : (ι → ℤ) → ℂ)
    (a : ∀ d, f d = 1 ↔ ∀ k, ∑ i, d i * r i k = 0)
    (b : ∀ d, f d = 1 ↔ ∀ k, ∑ i, d i * s i k = 0) :
    ∀ d : ι → ℤ, (∀ k, ∑ i, d i * r i k = 0) ↔ (∀ k, ∑ i, d i * s i k = 0) :=
  fun d => (a d).symm.trans (b d)

theorem variance (x y a b : ℝ) (t : x^2+y^2=1) :
    (a*x-b*y)^2+(a*y+b*x)^2 = a^2+b^2 := by
  calc
    _ = (a^2+b^2)*(x^2+y^2) := by ring
    _ = _ := by rw [t,mul_one]

theorem sample_gap (x : ℝ) (h : x ≤ 8/100) (a : ℝ) (hit : 1/2 ≤ a) :
    42/100 ≤ a-x := by linarith

theorem block_bound : (2:ℚ)/256/(42/100)^2 < 1/20 := by norm_num

theorem majority_bound :
    9*((1716:ℚ)/20^7 + 1287/20^8 + 715/20^9 + 286/20^10 +
        78/20^11 + 13/20^12 + 1/20^13) < 1/50000 := by norm_num

theorem two_clocks (t u : ℤ) :
    2*t+3*u-(2*t+3*u) = 0 ∧ 3*t+2*u-(2*t+3*u)=t-u := by omega

end Recovery478

#print axioms Recovery478.isolate
#print axioms Recovery478.no_offset
#print axioms Recovery478.difference
#print axioms Recovery478.variance
#print axioms Recovery478.sample_gap
#print axioms Recovery478.block_bound
#print axioms Recovery478.majority_bound
#print axioms Recovery478.two_clocks
