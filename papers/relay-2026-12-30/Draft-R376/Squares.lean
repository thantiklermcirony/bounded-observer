import Mathlib

/-!
R376. Bounds for two independent draws from the same rate distribution.
This file treats the scalar inequalities at a fixed frequency.
The operator model and spectral representation are separate inputs.
-/

namespace Squares376
noncomputable section

def x (a w : ℝ) : ℝ := (a^2 - w^2) / (a^2 + w^2)
def y (a w : ℝ) : ℝ := 2*a*w / (a^2 + w^2)
def gap (a b : ℝ) : ℝ := ((a-b)/(a+b))^2

variable {a b : ℝ}

theorem circle (ha : 0 < a) (w : ℝ) : x a w ^ 2 + y a w ^ 2 = 1 := by
  have h : 0 < a^2 + w^2 := by positivity
  unfold x y
  field_simp
  ring

theorem mismatch (ha : 0 < a) (w : ℝ) :
    1 - y a w = (a-w)^2 / (a^2 + w^2) := by
  have h : 0 < a^2 + w^2 := by positivity
  unfold y
  field_simp
  ring

theorem matched (ha : 0 < a) (w : ℝ) : 1 - y a w = 0 ↔ a = w := by
  have h : 0 < a^2 + w^2 := by positivity
  rw [mismatch ha, div_eq_zero_iff]
  simp [h.ne', sub_eq_zero]

theorem squares (ha : 0 < a) (hb : 0 < b) (w : ℝ) :
    1 - y a w * y b w - gap a b =
      4*a*b*(a*b-w^2)^2 / ((a+b)^2*(a^2+w^2)*(b^2+w^2)) := by
  have h₁ : 0 < a^2 + w^2 := by positivity
  have h₂ : 0 < b^2 + w^2 := by positivity
  unfold y gap
  field_simp
  ring

theorem lower (ha : 0 < a) (hb : 0 < b) (w : ℝ) :
    gap a b ≤ 1 - y a w * y b w := by
  rw [← sub_nonneg, squares ha hb]
  positivity

theorem equality (ha : 0 < a) (hb : 0 < b) (w : ℝ) :
    1 - y a w * y b w - gap a b = 0 ↔ a*b = w^2 := by
  have h : 0 < (a+b)^2*(a^2+w^2)*(b^2+w^2) := by positivity
  rw [squares ha hb, div_eq_zero_iff]
  simp [h.ne', ha.ne', hb.ne', sub_eq_zero]

variable {ι : Type*} {s : Finset ι} {p r : ι → ℝ}

/-- Average over two independent rates. The real part of the mean
squared complex response gives a bound at any fixed frequency. -/
theorem spread (hp : ∀ i ∈ s, 0 ≤ p i) (hs : ∑ i ∈ s, p i = 1)
    (hr : ∀ i ∈ s, 0 < r i) (w : ℝ) :
    ∑ i ∈ s, p i * (∑ j ∈ s, p j * gap (r i) (r j)) ≤
      1 + (∑ i ∈ s, p i * x (r i) w)^2 - (∑ i ∈ s, p i * y (r i) w)^2 := by
  let M := ∑ i ∈ s, p i * y (r i) w
  calc
    _ ≤ ∑ i ∈ s, p i * (1 - y (r i) w * M) := by
      refine Finset.sum_le_sum fun i hi => mul_le_mul_of_nonneg_left ?_ (hp i hi)
      calc
        _ ≤ ∑ j ∈ s, p j * (1 - y (r i) w * y (r j) w) :=
          Finset.sum_le_sum fun j hj =>
            mul_le_mul_of_nonneg_left (lower (hr i hi) (hr j hj) w) (hp j hj)
        _ = 1 - y (r i) w * M := by
          simp only [M, mul_sub, mul_one, Finset.sum_sub_distrib, hs, Finset.mul_sum]
          congr 1
          exact Finset.sum_congr rfl fun j _ => by ring
    _ = 1 - M^2 := by
      simp only [mul_sub, mul_one, Finset.sum_sub_distrib, hs, ← mul_assoc,
        ← Finset.sum_mul]
      rw [pow_two]
    _ ≤ _ := sub_le_sub (le_add_of_nonneg_right (sq_nonneg _)) le_rfl


theorem mean_mismatch (hp : ∀ i ∈ s, 0 ≤ p i) (hs : ∑ i ∈ s, p i = 1)
    (hr : ∀ i ∈ s, 0 < r i) {w : ℝ} (hw : 0 ≤ w) :
    ∑ i ∈ s, p i * (1 - y (r i) w) ≤
      1 + (∑ i ∈ s, p i * x (r i) w)^2 - (∑ i ∈ s, p i * y (r i) w)^2 := by
  let M := ∑ i ∈ s, p i * y (r i) w
  have hm : 0 ≤ M := by
    refine Finset.sum_nonneg fun i hi => mul_nonneg (hp i hi) ?_
    have ri := hr i hi
    unfold y
    positivity
  have ht : M ≤ 1 := by
    calc
      _ ≤ ∑ i ∈ s, p i * 1 := by
        refine Finset.sum_le_sum fun i hi => mul_le_mul_of_nonneg_left ?_ (hp i hi)
        rw [← sub_nonneg, mismatch (hr i hi)]
        positivity
      _ = 1 := by simp [hs]
  simp only [mul_sub, mul_one, Finset.sum_sub_distrib, hs]
  have hm2 : M^2 ≤ M := by
    rw [pow_two]
    exact mul_le_of_le_one_right hm ht
  exact sub_le_sub (le_add_of_nonneg_right (sq_nonneg _)) hm2

theorem locked (hp : ∀ i ∈ s, 0 < p i) (hs : ∑ i ∈ s, p i = 1)
    (hr : ∀ i ∈ s, 0 < r i) {w : ℝ} (hw : 0 ≤ w)
    (h0 : 1 + (∑ i ∈ s, p i * x (r i) w)^2 - (∑ i ∈ s, p i * y (r i) w)^2 = 0) :
    ∀ i ∈ s, r i = w := by
  have hn : ∀ i ∈ s, 0 ≤ p i * (1 - y (r i) w) := by
    intro i hi
    refine mul_nonneg (hp i hi).le ?_
    rw [mismatch (hr i hi)]
    positivity
  have h := mean_mismatch (fun i hi => (hp i hi).le) hs hr hw
  rw [h0] at h
  have he := (Finset.sum_eq_zero_iff_of_nonneg hn).mp
    (le_antisymm h (Finset.sum_nonneg hn))
  intro i hi
  exact (matched (hr i hi) w).mp ((mul_eq_zero.mp (he i hi)).resolve_left (hp i hi).ne')

#print axioms circle
#print axioms mismatch
#print axioms matched
#print axioms squares
#print axioms lower
#print axioms equality
#print axioms spread
#print axioms mean_mismatch
#print axioms locked

end
end Squares376
