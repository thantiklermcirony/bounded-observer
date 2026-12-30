import Mathlib.Algebra.Field.GeomSum
import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Return415
 
theorem series (z : ℂ) (n : ℕ) :
    z^n - 1 = (z-1)*(∑ i ∈ Finset.range n, z^i) := by
  rw [mul_comm, geom_sum_mul]

/-- A geometric sum small in mean square forces a return one step past its end. -/
theorem modeReturn (z a : ℂ) (n : ℕ) (unit : ‖z‖ = 1)
    (geom : z^n - 1 = (z-1)*a) :
    ‖z^n - 1‖^2 ≤ 4*‖a‖^2 := by
  have h : ‖z-1‖ ≤ 2 := by
    have t := norm_sub_le z 1
    rw [unit, norm_one] at t
    linarith
  rw [geom, norm_mul, mul_pow]
  exact mul_le_mul_of_nonneg_right (by nlinarith [norm_nonneg (z-1)]) (sq_nonneg _)

theorem scoreGap {ι : Type*} [Fintype ι] (w c : ι → ℝ) (N eps rad : ℝ)
    (pos : ∀ i, 0 ≤ w i)
    (mass : ∑ i, w i = N*(N-1))
    (floor : ∀ i, (N-1)*c i ≤ (N-1)*2*eps-1)
    (expansion : rad = N+∑ i, w i*c i)
    (n : 1 < N) : rad ≤ 2*eps*N*(N-1) := by
  have h := Finset.sum_le_sum (s := Finset.univ) (fun i _ =>
    mul_le_mul_of_nonneg_left (floor i) (pos i))
  simp only [← mul_assoc, ← Finset.sum_mul] at h
  have t : (∑ i, w i * (N-1)*c i) = (∑ i, w i*c i)*(N-1) := by
    rw [Finset.sum_mul]
    exact Finset.sum_congr rfl fun _ _ => by ring
  rw [t, mass] at h
  apply le_of_mul_le_mul_right _ (sub_pos.mpr n)
  rw [expansion]
  linarith

theorem forcedReturn {ι : Type*} [Fintype ι] (z a : ι → ℂ) (w : ι → ℝ) (n : ℕ)
    (unit : ∀ i, ‖z i‖ = 1)
    (geom : ∀ i, z i ^ n - 1 = (z i-1)*a i)
    (pos : ∀ i, 0 ≤ w i)
    (eps N : ℝ) (bound : ∑ i, w i * ‖a i‖^2 ≤ 2*eps*N*(N-1)) :
    ∑ i, w i * ‖z i ^ n - 1‖^2 ≤ 8*eps*N*(N-1) := by
  have h := Finset.sum_le_sum (s := Finset.univ) (fun i _ =>
    mul_le_mul_of_nonneg_left (modeReturn (z i) (a i) n (unit i) (geom i)) (pos i))
  have t : (∑ i, w i * (4 * ‖a i‖ ^ 2)) = 4 * (∑ i, w i * ‖a i‖ ^ 2) := by
    rw [Finset.mul_sum]
    exact Finset.sum_congr rfl fun _ _ => by ring
  rw [t] at h
  linarith

end Return415

#print axioms Return415.series
#print axioms Return415.modeReturn
#print axioms Return415.scoreGap
#print axioms Return415.forcedReturn
