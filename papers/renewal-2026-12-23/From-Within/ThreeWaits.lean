import Mathlib
noncomputable section
open Real
namespace ThreeWaits

def band (x a : ℝ) := x / (x+a)
def test (b u v w : ℝ) :=
    (b+1)^2 / 24 * u - (b+4)^2 / 15 * v + (b+9)^2 / 40 * w
def cost (b x : ℝ) := x*(x-b)^2 / ((x+1)*(x+4)*(x+9))

theorem split {x : ℝ} (hx : 0 ≤ x) (b : ℝ) :
    test b (band x 1) (band x 4) (band x 9) = cost b x := by
  unfold test band cost
  field_simp
  ring

theorem detect {x : ℝ} (hx : 0 ≤ x) (b : ℝ) :
    0 ≤ cost b x ∧ (cost b x = 0 ↔ x = 0 ∨ x = b) := by
  unfold cost
  refine ⟨by positivity, ?_⟩
  have h : (x+1)*(x+4)*(x+9) ≠ 0 := by positivity
  simp [div_eq_zero_iff,h,sub_eq_zero]

variable {ι : Type*} [Fintype ι]
def meter (w x : ι → ℝ) (a : ℝ) := ∑ i, w i * band (x i) a

theorem data (w x : ι → ℝ) (hx : ∀ i, 0 ≤ x i) (b : ℝ) :
    test b (meter w x 1) (meter w x 4) (meter w x 9) = ∑ i, w i * cost b (x i) := by
  unfold test meter
  rw [Finset.mul_sum,Finset.mul_sum,Finset.mul_sum,← Finset.sum_sub_distrib,
      ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  rw [← split (hx i) b]
  unfold test
  ring

theorem exactTest (w x : ι → ℝ) (hw : ∀ i, 0 ≤ w i) (hx : ∀ i, 0 ≤ x i) (b : ℝ) :
    test b (meter w x 1) (meter w x 4) (meter w x 9) = 0 ↔
      ∀ i, w i ≠ 0 → x i = 0 ∨ x i = b := by
  rw [data w x hx b,Finset.sum_eq_zero_iff_of_nonneg
      (fun i _ => mul_nonneg (hw i) (detect (hx i) b).1)]
  constructor
  · intro h i ne
    exact (detect (hx i) b).2.mp ((mul_eq_zero.mp (h i (Finset.mem_univ i))).resolve_left ne)
  · intro h i _
    by_cases z : w i = 0
    · rw [z,zero_mul]
    · rw [(detect (hx i) b).2.mpr (h i z),mul_zero]

theorem recover (w x : ι → ℝ) (hw : ∀ i, 0 ≤ w i) (hx : ∀ i, 0 ≤ x i)
    {b : ℝ} (hb : 0 < b)
    (zero : test b (meter w x 1) (meter w x 4) (meter w x 9) = 0)
    (moves : meter w x 4 < meter w x 1) :
    (4*meter w x 4-meter w x 1)/(meter w x 1-meter w x 4) = b := by
  apply (div_eq_iff (sub_pos.mpr moves).ne').mpr
  have h := (exactTest w x hw hx b).mp zero
  unfold meter
  rw [Finset.mul_sum,← Finset.sum_sub_distrib,← Finset.sum_sub_distrib,Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i _
  by_cases z : w i = 0
  · simp [z]
  rcases h i z with a|a
  · simp [a,band]
  · rw [a]
    unfold band
    field_simp
    ring

/-- Weighted control of any chosen part of the measured spectrum. -/
theorem stability (w x : ι → ℝ) (hw : ∀ i, 0 ≤ w i) (hx : ∀ i, 0 ≤ x i)
    (b : ℝ) (s : Finset ι) {c : ℝ} (floor : ∀ i ∈ s, c ≤ cost b (x i)) :
    c*(∑ i ∈ s, w i) ≤ test b (meter w x 1) (meter w x 4) (meter w x 9) := by
  rw [data w x hx b,Finset.mul_sum]
  apply le_trans _ (Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ s)
    (f := fun i => w i * cost b (x i)) fun i _ _ => mul_nonneg (hw i) (detect (hx i) b).1)
  apply Finset.sum_le_sum
  intro i h
  rw [mul_comm]
  exact mul_le_mul_of_nonneg_left (floor i h) (hw i)

/-- Any cross signal supported by the measured spectrum has a
common even time factor. Its signed coefficients need not be positive. -/
theorem transport (w x c : ι → ℝ) (hw : ∀ i, 0 ≤ w i) (hx : ∀ i, 0 ≤ x i)
    (support : ∀ i, w i = 0 → c i = 0)
    {b : ℝ} (hb : 0 < b)
    (zero : test b (meter w x 1) (meter w x 4) (meter w x 9) = 0)
    (f : ℝ → ℝ) (hf : f 0 = 0) :
    ∑ i, c i * f (x i) = (f b / b) * ∑ i, c i * x i := by
  have h := (exactTest w x hw hx b).mp zero
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i _
  by_cases z : w i = 0
  · simp [support i z]
  rcases h i z with a|a
  · simp [a,hf]
  · rw [a]
    field_simp

end ThreeWaits

#print axioms ThreeWaits.split
#print axioms ThreeWaits.detect
#print axioms ThreeWaits.data
#print axioms ThreeWaits.exactTest
#print axioms ThreeWaits.recover
#print axioms ThreeWaits.stability
#print axioms ThreeWaits.transport
