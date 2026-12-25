import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination

namespace Cost
noncomputable section

-- x are aligned coordinates of a unit one-seed output. y are coordinates
-- after annihilating one selected quantum from the vacuum-seed output.
theorem occupation {ι : Type} (s : Finset ι) (x y : ι → ℝ)
    (hx : ∑ i ∈ s, x i ^ 2 = 1) :
    (∑ i ∈ s, x i * y i)^2 ≤ ∑ i ∈ s, y i ^ 2 := by
  have h := Finset.sum_mul_sq_le_sq_mul_sq s x y
  rw [hx, one_mul] at h
  exact h

theorem cutoff {ι : Type} (s : Finset ι) (x y : ι → ℝ) (p b : ℝ)
    (hb : 0≤b) (hx : ∑ i ∈ s, x i ^ 2 = 1-p)
    (bound : b ≤ ∑ i ∈ s, x i * y i) :
    b^2 ≤ (1-p) * ∑ i ∈ s, y i ^ 2 := by
  have h := Finset.sum_mul_sq_le_sq_mul_sq s x y
  rw [hx] at h
  exact le_trans (pow_le_pow_left₀ hb bound 2) h

theorem oneCap (c x y u : ℝ) (h : y≤u) :
    2*c*x*y-y^2 ≤ 2*c*x*min (c*x) u-(min (c*x) u)^2 := by
  rcases le_total (c*x) u with a|a
  · rw [min_eq_left a]
    nlinarith [sq_nonneg (c*x-y)]
  · rw [min_eq_right a]
    nlinarith [mul_nonneg (sub_nonneg.mpr a) (sub_nonneg.mpr h),sq_nonneg (u-y)]

theorem best {ι : Type} (s : Finset ι) (x y u z : ι → ℝ) (c : ℝ) (hc : 0<c)
    (h : ∀ i ∈ s, y i ≤ u i)
    (rule : ∀ i ∈ s, z i=min (c*x i) (u i))
    (budget : ∑ i ∈ s, y i^2 ≤ ∑ i ∈ s, z i^2) :
    ∑ i ∈ s, x i*y i ≤ ∑ i ∈ s, x i*z i := by
  have h0 : ∑ i ∈ s, (2*c*(x i*y i)-y i^2) ≤
      ∑ i ∈ s, (2*c*(x i*z i)-z i^2) := by
    apply Finset.sum_le_sum
    intro i hi
    rw [rule i hi, ← mul_assoc, ← mul_assoc]
    exact oneCap c (x i) (y i) (u i) (h i hi)
  rw [Finset.sum_sub_distrib,Finset.sum_sub_distrib,← Finset.mul_sum,← Finset.mul_sum] at h0
  exact le_of_mul_le_mul_left (by linarith : 2*c*(∑ i ∈ s, x i*y i) ≤
    2*c*(∑ i ∈ s, x i*z i)) (by positivity : 0<2*c)

theorem independent (b n g e : ℝ) (signal : g≤b) (cost : b^2≤n)
    (budget : n≤e) (h : 0≤g) : g^2≤e :=
  le_trans (pow_le_pow_left₀ h signal 2) (le_trans cost budget)

-- File after the two coherent branches are recombined.
def yup (x : ℝ) := (Real.cos x + Real.sin x)^2/2
def nope (x : ℝ) := (Real.cos x - Real.sin x)^2/2

theorem probabilities (x : ℝ) :
    yup x + nope x=1 ∧ yup x - nope x=Real.sin (2*x) := by
  unfold yup nope
  rw [Real.sin_two_mul]
  constructor
  · nlinarith [Real.cos_sq_add_sin_sq x]
  · ring

theorem visibility (x : ℝ) :
    (Real.cos x+Real.sin x)*(Real.cos x-Real.sin x)=Real.cos (2*x) := by
  rw [Real.cos_two_mul']
  ring

theorem circle (x : ℝ) : (2*yup x-1)^2+Real.cos (2*x)^2=1 := by
  obtain ⟨a,b⟩ := probabilities x
  have h : 2*yup x-1=Real.sin (2*x) := by linarith
  rw [h,add_comm,Real.cos_sq_add_sin_sq]

theorem repeated (x : ℝ) (n : ℕ) :
    (Real.cos (2*x)^n)^2=(1-(2*yup x-1)^2)^n := by
  rw [← pow_mul,Nat.mul_comm,pow_mul,show Real.cos (2*x)^2=1-(2*yup x-1)^2 from by
    linarith [circle x]]

end
end Cost

#print axioms Cost.occupation
#print axioms Cost.cutoff
#print axioms Cost.oneCap
#print axioms Cost.best
#print axioms Cost.independent
#print axioms Cost.probabilities
#print axioms Cost.visibility
#print axioms Cost.circle
#print axioms Cost.repeated
