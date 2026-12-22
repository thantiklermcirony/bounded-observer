import SharedLaw
noncomputable section
open Real Finset
namespace Earliest

theorem tangent {x : ℝ} (h : 0 ≤ x) (k : x ≠ π/2) :
    π^2/4 - x^2 < π*cos x := by
  rcases lt_or_gt_of_ne k with l|l
  · set y := π/2-x with ey
    have yp : 0 < y := by linarith
    have p : π < 3.2 := by linarith [pi_lt_d2]
    have q : 0 < π := pi_pos
    have h6 : π*y ≤ 6 := by nlinarith [mul_nonneg q.le h]
    have s : π*(y-y^3/6) < π*sin y := mul_lt_mul_of_pos_left (sin_gt_sub_cube yp) pi_pos
    rw [ey,Real.sin_pi_div_two_sub] at s
    have t := mul_le_mul_of_nonneg_right h6 (sq_nonneg y)
    rw [ey] at t
    nlinarith
  · have p : π*sin (x-π/2) ≤ π*(x-π/2) :=
      mul_le_mul_of_nonneg_left (sin_le (by linarith)) pi_pos.le
    rw [sin_sub,cos_pi_div_two,sin_pi_div_two] at p
    nlinarith [sq_pos_of_pos (sub_pos.mpr l)]

variable {I : Type*} [Fintype I]

def defect (x : ℝ) := π*cos x - (π^2/4-x^2)

theorem positive {x : ℝ} (h : 0 ≤ x) : 0 ≤ defect x ∧ (defect x = 0 ↔ x = π/2) := by
  by_cases e : x = π/2
  · rw [e,defect,cos_pi_div_two]
    constructor <;> norm_num <;> nlinarith
  · have u : 0 < defect x := sub_pos.mpr (tangent h e)
    exact ⟨u.le,iff_of_false u.ne' e⟩

theorem budget (p x : I → ℝ) (mass : ∑ i, p i = 1) :
    ∑ i, p i * defect (x i) =
      π*(∑ i, p i*cos (x i)) - π^2/4 + ∑ i, p i*(x i)^2 := by
  have a (i : I) : p i * defect (x i) =
      π*(p i*cos (x i)) - (π^2/4)*p i + p i*(x i)^2 := by unfold defect; ring
  simp_rw [a]
  rw [Finset.sum_add_distrib,Finset.sum_sub_distrib,← Finset.mul_sum,← Finset.mul_sum,mass,mul_one]

theorem rigidity (p x : I → ℝ) (norm : ∑ i, p i = 1)
    (hp : ∀ i, 0 < p i) (hx : ∀ i, 0 ≤ x i)
    (zero : ∑ i, p i*cos (x i) = 0)
    (small : ∑ i, p i*(x i)^2 ≤ π^2/4) : ∀ i, x i = π/2 := by
  have e := budget p x norm
  rw [zero] at e
  have u : ∀ i, 0 ≤ p i * defect (x i) :=
    fun i => mul_nonneg (hp i).le (positive (hx i)).1
  intro i
  have l := Finset.single_le_sum (s := univ) (f := fun j => p j * defect (x j))
    (fun j _ => u j) (mem_univ i)
  have z : p i * defect (x i) = 0 := by linarith [u i]
  exact (positive (hx i)).2.mp ((mul_eq_zero.mp z).resolve_left (hp i).ne')

end Earliest

#print axioms Earliest.tangent
#print axioms Earliest.positive
#print axioms Earliest.budget
#print axioms Earliest.rigidity
