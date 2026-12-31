import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace Inside513

variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]

/-- Six pair constraints on four unit directions force a common lower bound. -/
theorem fourUnitBound (u v w z : V) (b : ℝ)
    (hu : ‖u‖ = 1) (hv : ‖v‖ = 1) (hw : ‖w‖ = 1) (hz : ‖z‖ = 1)
    (huv : 1 + inner ℝ u v ≤ b) (huw : 1 + inner ℝ u w ≤ b)
    (huz : 1 + inner ℝ u z ≤ b) (hvw : 1 + inner ℝ v w ≤ b)
    (hvz : 1 + inner ℝ v z ≤ b) (hwz : 1 + inner ℝ w z ≤ b) :
    2 / 3 ≤ b := by
  have h : 0 ≤ inner ℝ (u + v + w + z) (u + v + w + z) := real_inner_self_nonneg
  simp only [inner_add_left, inner_add_right, real_inner_self_eq_norm_sq, hu, hv, hw, hz,
    real_inner_comm u v, real_inner_comm u w, real_inner_comm u z, real_inner_comm v w,
    real_inner_comm v z, real_inner_comm w z] at h
  linarith only [h, huv, huw, huz, hvw, hvz, hwz]

/-- The same obstruction on any finite family of at least two directions. -/
theorem finiteUnitBound {ι : Type*} [Fintype ι] (v : ι → V) (b : ℝ)
    (size : 1 < Fintype.card ι) (unit : ∀ i, ‖v i‖ = 1)
    (pair : ∀ i j, i ≠ j → 1 + inner ℝ (v i) (v j) ≤ b) :
    ((Fintype.card ι : ℝ) - 2) / ((Fintype.card ι : ℝ) - 1) ≤ b := by
  classical
  let n : ℝ := Fintype.card ι
  have hn : 1 < n := by unfold n; exact_mod_cast size
  let s := ∑ i, v i
  have row (i : ι) : inner ℝ (v i) s ≤ n * (b - 1) + (2 - b) := by
    unfold s
    rw [inner_sum]
    calc
      _ ≤ ∑ j : ι, ((b - 1) + if j = i then 2 - b else 0) := by
        apply Finset.sum_le_sum
        intro j _
        by_cases h : j = i
        · subst j
          rw [ite_eq_left rfl, real_inner_self_eq_norm_sq, unit]
          linarith
        · rw [ite_eq_right h]
          linarith only [pair i j (Ne.symm h)]
      _ = _ := by simp [Finset.sum_add_distrib, n, mul_sub]
  have hsum : 0 ≤ n * (n * (b - 1) + (2 - b)) := by
    calc
      0 ≤ inner ℝ s s := real_inner_self_nonneg
      _ = ∑ i, inner ℝ (v i) s := sum_inner _ _ _
      _ ≤ ∑ _i : ι, (n * (b - 1) + (2 - b)) := Finset.sum_le_sum fun i _ => row i
      _ = _ := by simp [n, mul_add]
  have h := nonneg_of_mul_nonneg_right hsum (zero_lt_one.trans hn)
  change (n - 2) / (n - 1) ≤ b
  exact (div_le_iff₀ (sub_pos.mpr hn)).mpr (by linarith only [h])

/-- The product deficit is nonnegative. -/
theorem threeSignNonneg {x y z : ℝ}
    (hx : x = 1 ∨ x = -1) (hy : y = 1 ∨ y = -1) (hz : z = 1 ∨ z = -1) :
    0 ≤ 1 - x * y * z := by
  rcases hx with rfl | rfl <;> rcases hy with rfl | rfl <;>
    rcases hz with rfl | rfl <;> norm_num

/-- A negative product requires at least one negative factor. -/
theorem threeSignBound {x y z : ℝ}
    (hx : x = 1 ∨ x = -1) (hy : y = 1 ∨ y = -1) (hz : z = 1 ∨ z = -1) :
    1 - x * y * z ≤ (1 - x) + (1 - y) + (1 - z) := by
  rcases hx with rfl | rfl <;> rcases hy with rfl | rfl <;>
    rcases hz with rfl | rfl <;> norm_num


/-- A normalized mean of N mutually orthogonal preparations with self-readings
bounded by one has squared norm at most 1/N. -/
theorem neutralCapacity {ι : Type*} [Fintype ι] (v : ι → V) (w : V)
    (size : 0 < Fintype.card ι)
    (mean : ∑ i, v i = (Fintype.card ι : ℝ) • w)
    (bound : ∀ i, inner ℝ (v i) (v i) ≤ 1)
    (ortho : ∀ i j, i ≠ j → inner ℝ (v i) (v j) = 0) :
    (Fintype.card ι : ℝ) * inner ℝ w w ≤ 1 := by
  have hn : (0 : ℝ) < Fintype.card ι := by exact_mod_cast size
  have row (i : ι) : inner ℝ (v i) (∑ j, v j) ≤ 1 := by
    rw [inner_sum, Finset.sum_eq_single i]
    · exact bound i
    · intro j _ h
      exact ortho i j (Ne.symm h)
    · simp
  have whole : inner ℝ (∑ i, v i) (∑ i, v i) ≤ (Fintype.card ι : ℝ) := by
    rw [sum_inner]
    simpa using Finset.sum_le_sum (s := Finset.univ) (fun i _ => row i)
  rw [mean, real_inner_smul_left, real_inner_smul_right] at whole
  exact (mul_le_mul_iff_right₀ hn).mp (by simpa using whole)

/-- If each axis mismatch dominates a nonnegative neutral mismatch, zero
cost forces exact agreement of all four vectors. -/
theorem meetingZero (x y z n : ℝ)
    (hn : 0 ≤ n) (hx : n ≤ x) (hy : n ≤ y) (hz : n ≤ z)
    (h : x+y+z-2*n ≤ 0) : n = 0 ∧ x = 0 ∧ y = 0 ∧ z = 0 := by
  constructor
  · linarith
  constructor
  · linarith
  constructor <;> linarith

end Inside513

#print axioms Inside513.fourUnitBound
#print axioms Inside513.finiteUnitBound
#print axioms Inside513.threeSignNonneg
#print axioms Inside513.threeSignBound
#print axioms Inside513.neutralCapacity
#print axioms Inside513.meetingZero
