import Mathlib
open Finset
namespace Stops
theorem variance {ι : Type} [Fintype ι] (w x : ι → ℝ) (c : ℝ)
    (nn : ∀ i, 0 ≤ w i) (mass : ∑ i, w i = 1)
    (first : ∑ i, w i*x i=c)
    (second : ∑ i, w i*(1-2*(x i)^2)=1-2*c^2)
    (i : ι) (pos : 0 < w i) : x i=c := by
  have lin (j : ι) : 2*(w j*(x j-c)^2) =
      (1+2*c^2)*w j - 4*c*(w j*x j) - w j*(1-2*(x j)^2) := by ring
  have zero : ∑ j, 2*(w j*(x j-c)^2)=0 := by
    simp_rw [lin]
    rw [sum_sub_distrib,sum_sub_distrib,← mul_sum,← mul_sum,mass,first,second]
    ring
  have q : 2*(w i*(x i-c)^2) ≤ ∑ j, 2*(w j*(x j-c)^2) := by
    apply single_le_sum _ (mem_univ i)
    intro j _
    have := nn j
    positivity
  have t : (x i-c)^2 ≤ 0 := by
    apply nonpos_of_mul_nonpos_right _ pos
    linarith
  nlinarith

theorem fold (u d : ℝ) (h : Real.cos (Real.pi*d) = -1) :
    Real.cos (2*Real.pi*(1/2-2*u)*d) = 1-2*Real.cos (2*Real.pi*u*d)^2 := by
  have z : Real.sin (Real.pi*d)=0 := by
    nlinarith [Real.sin_sq_add_cos_sq (Real.pi*d)]
  rw [show 2*Real.pi*(1/2-2*u)*d=Real.pi*d-2*(2*Real.pi*u*d) by ring,
      Real.cos_sub,h,z,Real.cos_two_mul]
  ring

theorem unit (u : ℝ) (hu : Irrational u) (n m : ℤ) (h : u*n=m) : n = 0 := by
  by_contra v
  have ne : (n:ℝ) ≠ 0 := by exact_mod_cast v
  apply hu
  exact ⟨(m:ℚ)/n, by push_cast; exact (eq_div_iff ne |>.mpr h).symm⟩

theorem unique (u : ℝ) (hu : Irrational u) (n : ℤ)
    (h : Real.cos (2*Real.pi*u*n)=Real.cos (2*Real.pi*u)) : n=1 ∨ n= -1 := by
  obtain ⟨m,r|r⟩ := Real.cos_eq_cos_iff.mp h
  · have k : u*((n-1:ℤ):ℝ)=((-m:ℤ):ℝ) := by
      push_cast
      apply mul_left_cancel₀ (show 2*Real.pi ≠ 0 by positivity)
      linarith
    exact Or.inl (by linarith [unit u hu (n-1) (-m) k])
  · have k : u*((n+1:ℤ):ℝ)=m := by
      push_cast
      apply mul_left_cancel₀ (show 2*Real.pi ≠ 0 by positivity)
      linarith
    exact Or.inr (by linarith [unit u hu (n+1) m k])

theorem blend (x c y : ℝ) (h : x < c) (k : c < y) :
    ∃ w : ℝ, 0 < w ∧ w < 1 ∧ w*x+(1-w)*y=c := by
  refine ⟨(y-c)/(y-x), div_pos (by linarith) (by linarith), ?_, ?_⟩
  · exact (div_lt_one (by linarith : 0 < y-x)).mpr (by linarith)
  · have hn : y-x ≠ 0 := by linarith
    field_simp
    ring
end Stops
#print axioms Stops.variance
#print axioms Stops.fold
#print axioms Stops.unit
#print axioms Stops.unique
#print axioms Stops.blend
