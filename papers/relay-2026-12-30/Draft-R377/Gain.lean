import Mathlib

/-! R377. Weighted squared-error gains for finite histories and labels.
The inequalities require only nonnegative weights. The centering identity
also uses normalization and the weighted mean of the predictions. -/
namespace Gain377
open Finset
noncomputable section

variable {H I : Type*} [Fintype H] [Fintype I]
variable {p : H → ℝ} {r a : H → I → ℝ} {q δ : I → ℝ} {repeats : ℝ}

theorem half_bound {z x y : ℝ} (hx : z^2 ≤ x) (hy : z^2 ≤ y) :
    z^2 ≤ (x+y)/2 := by
  linarith only [hx, hy]

omit [Fintype I] in
theorem centered (hn : ∑ h, p h = 1) (i : I) (hm : ∑ h, p h * r h i = q i) :
    ∑ h, p h * (r h i - q i)^2 = (∑ h, p h * (r h i)^2) - (q i)^2 := by
  calc
    _ = ∑ h, (p h * (r h i)^2 - (p h * r h i) * (2*q i) + p h * (q i)^2) := by
      exact sum_congr rfl fun _ _ => by ring
    _ = _ := by rw [sum_add_distrib, sum_sub_distrib, ← sum_mul, ← sum_mul, hn, hm]; ring

theorem split (p : H → ℝ) (r a : H → I → ℝ) (q : I → ℝ) :
    (∑ h, p h * ∑ i, ((r h i-q i)^2 - (r h i-a h i)^2)) =
      (∑ h, p h * ∑ i, (r h i-q i)^2) - (∑ h, p h * ∑ i, (r h i-a h i)^2) := by
  simp only [sum_sub_distrib, mul_sub]

theorem gain_le (hp : ∀ h, 0 ≤ p h) (r a : H → I → ℝ) (q : I → ℝ) :
    (∑ h, p h * ∑ i, ((r h i-q i)^2 - (r h i-a h i)^2)) ≤
      ∑ h, p h * ∑ i, (r h i-q i)^2 := by
  rw [split]
  exact sub_le_self _ (sum_nonneg fun h _ =>
    mul_nonneg (hp h) (sum_nonneg fun _ _ => sq_nonneg _))

theorem surplus (hi : ∀ i, ∑ h, p h * (r h i-q i)^2 ≤ δ i)
    (hs : ∑ i, δ i = repeats - ∑ i, (q i)^2) :
    (∑ h, p h * ∑ i, (r h i-q i)^2) ≤ repeats - ∑ i, (q i)^2 := by
  simp only [Finset.mul_sum]
  rw [sum_comm, ← hs]
  exact sum_le_sum fun i _ => hi i

theorem gain_bound (hp : ∀ h, 0 ≤ p h) (a : H → I → ℝ)
    (hi : ∀ i, ∑ h, p h * (r h i-q i)^2 ≤ δ i)
    (hs : ∑ i, δ i = repeats - ∑ i, (q i)^2) :
    (∑ h, p h * ∑ i, ((r h i-q i)^2 - (r h i-a h i)^2)) ≤
      repeats - ∑ i, (q i)^2 :=
  (gain_le hp r a q).trans (surplus hi hs)

theorem zero_surplus (hp : ∀ h, 0 ≤ p h)
    (hi : ∀ i, ∑ h, p h * (r h i-q i)^2 ≤ δ i)
    (hs : ∑ i, δ i = repeats - ∑ i, (q i)^2)
    (hz : repeats = ∑ i, (q i)^2) {h : H} (hh : 0 < p h) (i : I) :
    r h i = q i := by
  have hle := surplus hi hs
  rw [hz, sub_self] at hle
  have nn (j : H) (_ : j ∈ univ) : 0 ≤ p j * ∑ k, (r j k-q k)^2 :=
    mul_nonneg (hp j) (sum_nonneg fun _ _ => sq_nonneg _)
  have he := (sum_eq_zero_iff_of_nonneg nn).mp (le_antisymm hle (sum_nonneg nn)) h (mem_univ _)
  have hrow := (mul_eq_zero.mp he).resolve_left hh.ne'
  have hsq := (sum_eq_zero_iff_of_nonneg (fun _ _ => sq_nonneg _)).mp hrow i (mem_univ _)
  exact sub_eq_zero.mp (sq_eq_zero_iff.mp hsq)

#print axioms half_bound
#print axioms centered
#print axioms split
#print axioms gain_le
#print axioms surplus
#print axioms gain_bound
#print axioms zero_surplus

end
end Gain377
