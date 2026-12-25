import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.LinearAlgebra.Span.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

noncomputable section
namespace QuietSector
open scoped RealInnerProductSpace

theorem response (p b : ℝ) (hb : 0 ≤ b) :
    0 < 1/(1+b*p^2) ∧ 1/(1+b*p^2) ≤ 1 := by
  have h : 0 ≤ b*p^2 := mul_nonneg hb (sq_nonneg p)
  constructor
  · positivity
  · rw [div_le_iff₀ (by positivity : 0 < 1+b*p^2)]
    linarith

theorem anyRatio (p d : ℝ) (hp : p ≠ 0) (hd : 0 < d) (hu : d ≤ 1) :
    0 ≤ (1-d)/(d*p^2) ∧ 1/(1+((1-d)/(d*p^2))*p^2) = d := by
  have nz := sq_pos_of_ne_zero hp
  constructor
  · exact div_nonneg (by linarith) (by positivity)
  · have e : 1 + (1-d)/(d*p^2)*p^2 = 1/d := by field_simp; ring
    rw [e,one_div,one_div,inv_inv]

theorem invert (p b d : ℝ) (hp : p ≠ 0) (hd : d ≠ 0)
    (law : (1+b*p^2)*d=1) : b=(1-d)/(d*p^2) := by
  rw [eq_div_iff (mul_ne_zero hd (pow_ne_zero 2 hp))]
  linear_combination law

variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]

def altered (b : ℝ) (u z : V) : V := z - (b*⟪u,z⟫) • u

theorem invisible (b : ℝ) (u z : V) (h : ⟪u,z⟫ = 0) : altered b u z = z := by
  simp [altered, h]

theorem separates (b : ℝ) (u : V) (h : ⟪u,u⟫ = 1) (hb : b ≠ 0) :
    altered b u u ≠ u := by
  intro bad
  have sub : b • u = 0 := by
    simpa [altered,h,sub_eq_self] using bad
  have hu : u = 0 := (smul_eq_zero.mp sub).resolve_left hb
  simp [hu] at h

theorem spanning (S : Set V) (hS : Submodule.span ℝ S = ⊤)
    (D E : V →ₗ[ℝ] V) (h : ∀ x ∈ S, D x = E x) : D = E := by
  ext x
  have hx : x ∈ Submodule.span ℝ S := by rw [hS]; trivial
  refine Submodule.span_induction (p := fun z _ => D z = E z) h ?_ ?_ ?_ hx
  · simp
  · intro x y _ _ ex ey
    simp [ex,ey]
  · intro a x _ ex
    simp [ex]

theorem polar (D : V →ₗ[ℝ] V) (x y : V)
    (hs : ⟪x,D y⟫ = ⟪y,D x⟫) :
    ⟪x+y,D (x+y)⟫ - ⟪x,D x⟫ - ⟪y,D y⟫ = 2*⟪x,D y⟫ := by
  rw [map_add,inner_add_left,inner_add_right,inner_add_right,hs]
  ring

theorem projector (b : ℝ) (u z : V) (hu : ⟪u,u⟫ = 1) (hb : b ≠ 1) :
    altered b u z + ((b/(1-b))*⟪u,altered b u z⟫) • u = z := by
  have coeff : b/(1-b)*⟪u,altered b u z⟫ = b*⟪u,z⟫ := by
    simp only [altered, inner_sub_right, real_inner_smul_right, hu, mul_one]
    have h : 1-b ≠ 0 := sub_ne_zero.mpr (Ne.symm hb)
    field_simp
  rw [coeff,altered,sub_add_cancel]

theorem flux (a b g h k : ℝ) :
    a*(h - g*k) + b*(k - g*h) = (a-g*b)*h + (b-g*a)*k := by
  ring

end QuietSector

#print axioms QuietSector.response
#print axioms QuietSector.anyRatio
#print axioms QuietSector.invert
#print axioms QuietSector.invisible
#print axioms QuietSector.separates
#print axioms QuietSector.spanning
#print axioms QuietSector.polar
#print axioms QuietSector.projector
#print axioms QuietSector.flux
