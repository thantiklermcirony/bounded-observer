import Mathlib
/-!
All-rest initial profile, velocities zero throughout at one instant.
Y is the coordinate mass rate at that instant, gdot the coordinate
rate of Gamma. Assume a regular centre and the two differentiated
mass identities on every strictly interior positive radius.
-/
noncomputable section
namespace Centre
open Set

theorem zero_start {L : ℝ} {Y gdot b μ R Γ : ℝ → ℝ} {G : ℝ}
    (gl : 0 < G) (cont : ContinuousOn Y (Icc 0 L))
    (zero : Y 0 = 0)
    (pos : ∀ x ∈ Ioo (0 : ℝ) L, 0 < b x ∧ 0 < μ x ∧ 0 < R x ∧ 0 < Γ x)
    (radial : ∀ x ∈ Ioo (0 : ℝ) L, HasDerivAt Y (b x * μ x * gdot x) x)
    (geometry : ∀ x ∈ Ioo (0 : ℝ) L, Γ x * gdot x = -G * Y x / R x) :
    ∀ x ∈ Icc (0 : ℝ) L, Y x = 0 := by
  have mono : AntitoneOn (fun x => (Y x)^2) (Icc (0 : ℝ) L) := by
    apply antitoneOn_of_hasDerivWithinAt_nonpos (f' := fun x => 2*Y x*(b x*μ x*gdot x))
      (convex_Icc _ _) (cont.pow 2)
    · rw [interior_Icc]
      intro x hx
      have k := (radial x hx).pow 2
      norm_num at k
      exact k.hasDerivWithinAt
    · rw [interior_Icc]
      intro x hx
      obtain ⟨bp,mp,rp,gp⟩ := pos x hx
      have eq : 2*Y x*(b x*μ x*gdot x) =
          -(2*b x*μ x*G*(Y x)^2/(Γ x*R x)) := by
        have v := (eq_div_iff rp.ne').mp (geometry x hx)
        field_simp
        linear_combination Y x * v
      rw [eq]
      exact neg_nonpos.mpr (by positivity)
  intro x hx
  have a := mono (left_mem_Icc.mpr (le_trans hx.1 hx.2)) hx hx.1
  simpa [zero] using a

#print axioms zero_start
end Centre
