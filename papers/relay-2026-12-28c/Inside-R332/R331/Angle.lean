import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace Angle331
noncomputable section

/-- Twice the signed area of the triangle with corners (0,0), (a,b), (c,d). -/
def area2 (a b c d : ℝ) := a*d - b*c
def sides (a b c d : ℝ) := a^2+b^2+c^2+d^2+(a-c)^2+(b-d)^2
def turn (a b c d : ℝ) : Prop :=
  c = a/2 - Real.sqrt 3*b/2 ∧ d = b/2 + Real.sqrt 3*a/2

theorem defect (a b c d : ℝ) :
    sides a b c d - 2*Real.sqrt 3*area2 a b c d =
    2*((c-a/2+Real.sqrt 3*b/2)^2 + (d-b/2-Real.sqrt 3*a/2)^2) := by
  unfold sides area2
  linear_combination -(a^2+b^2)/2 * Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 3)

theorem triangle (a b c d : ℝ) :
    2*Real.sqrt 3*area2 a b c d ≤ sides a b c d := by
  rw [← sub_nonneg, defect]
  exact mul_nonneg (by norm_num) (add_nonneg (sq_nonneg _) (sq_nonneg _))

theorem sharp (a b c d : ℝ) :
    sides a b c d = 2*Real.sqrt 3*area2 a b c d ↔ turn a b c d := by
  rw [← sub_eq_zero, defect]
  constructor
  · intro h
    have h1 : (c-a/2+Real.sqrt 3*b/2)^2 = 0 := by
      linarith [sq_nonneg (c-a/2+Real.sqrt 3*b/2), sq_nonneg (d-b/2-Real.sqrt 3*a/2)]
    have h2 : (d-b/2-Real.sqrt 3*a/2)^2 = 0 := by linarith
    rw [sq_eq_zero_iff] at h1 h2
    exact ⟨by linarith, by linarith⟩
  · rintro ⟨rfl,rfl⟩
    ring

theorem six (D : ℝ) (h : 4*Real.sqrt 3 ≤ 4*Real.sqrt D) : 6 ≤ 2*D := by
  have h1 : Real.sqrt 3 ≤ Real.sqrt D := by linarith
  have hp : 0 < D := Real.sqrt_pos.mp (lt_of_lt_of_le
    (Real.sqrt_pos.mpr (by norm_num : (0:ℝ) < 3)) h1)
  have h2 := (Real.sqrt_le_sqrt_iff hp.le).mp h1
  linarith

/-- The two global sums are hypotheses. D is the determinant of the period
energy in the application. The harmonic and topological arguments are separate. -/
theorem aggregate {ι : Type*} (s : Finset ι) (a b c d : ι → ℝ) (D : ℝ)
    (area : ∑ i ∈ s, area2 (a i) (b i) (c i) (d i) = 2)
    (cost : ∑ i ∈ s, sides (a i) (b i) (c i) (d i) = 4*Real.sqrt D) :
    6 ≤ 2*D ∧ (2*D = 6 ↔ ∀ i ∈ s, turn (a i) (b i) (c i) (d i)) := by
  have each := fun (i : ι) (_ : i ∈ s) => triangle (a i) (b i) (c i) (d i)
  have h := Finset.sum_le_sum each
  rw [← Finset.mul_sum,area,cost] at h
  have total : (∑ i ∈ s, 2*Real.sqrt 3*area2 (a i) (b i) (c i) (d i)) =
      4*Real.sqrt 3 := by rw [← Finset.mul_sum,area]; ring
  refine ⟨six D (by linarith), ?_⟩
  rw [show (2*D = 6) ↔ (4*Real.sqrt 3 = 4*Real.sqrt D) by
    constructor
    · intro h1
      rw [show D = 3 from by linarith]
    · intro h1
      have e : Real.sqrt D = Real.sqrt 3 := by linarith
      have hp := Real.sqrt_pos.mp (show 0 < Real.sqrt D from
        e.symm ▸ Real.sqrt_pos.mpr (by norm_num : (0:ℝ) < 3))
      have sq := Real.sq_sqrt hp.le
      rw [e,Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 3)] at sq
      linarith]
  rw [← total, ← cost, Finset.sum_eq_sum_iff_of_le each]
  exact forall_congr' fun i => forall_congr' fun _ => eq_comm.trans (sharp _ _ _ _)

/-- q and q/D denote the primal and dual quadratic forms at one direction. -/
theorem speed_ratio (V F D q : ℝ) (hv : 0 < V) (hf : 0 < F)
    (hd : 0 < D) (hq : 0 < q) : (q/V) / ((q/D)/F) = (F/V)*D := by
  field_simp

/-- Eliminate a central site on one triangular face. The least added energy is
one third of the boundary energy, for arbitrary vertex values. -/
theorem centre (x y z w : ℝ) :
    (w-x)^2+(w-y)^2+(w-z)^2 =
    ((x-y)^2+(y-z)^2+(z-x)^2)/3 + 3*(w-(x+y+z)/3)^2 := by
  ring

theorem refine_ratio (a b c : ℝ) :
    2*((5/3*a)*(5/3*c)-(5/3*b)^2) = (25/9)*(2*(a*c-b^2)) := by
  ring

#print axioms defect
#print axioms triangle
#print axioms sharp
#print axioms six
#print axioms aggregate
#print axioms speed_ratio
#print axioms centre
#print axioms refine_ratio

end
end Angle331
