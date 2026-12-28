import Mathlib.Basic.Complex.Basic
import Mathlib.LinearAlgebra.Matrix.Notation
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring

/-!
R336. The inverse calculation for a single oriented triangle.

After fixing phases, edges run from vertex 0 to 1, 1 to 2, and 2 to 0.
The boundary matrix has vertices as rows and edges as columns.
The weights below are given, with no global compatibility assumed.
-/

namespace Inverse336
noncomputable section
open Matrix

/-- Each nonzero edge row killing a reference column has a unique
complex weight. Rephasing this weight is a separate step. -/
theorem row {a b x y : ℂ} (ha : a ≠ 0) (hb : b ≠ 0)
    (hn : (x, y) ≠ (0, 0)) (h : x*a + y*b = 0) :
    ∃! u : ℂ, u ≠ 0 ∧ x = -u/a ∧ y = u/b := by
  have hx : x = -(y*b)/a := (eq_div_iff ha).mpr (eq_neg_of_add_eq_zero_left h)
  have hy : y = y*b/b := (eq_div_iff hb).mpr rfl
  have hu : y*b ≠ 0 := by
    intro hz
    rw [hz, neg_zero, zero_div] at hx
    rw [hz, zero_div] at hy
    exact hn (Prod.ext hx hy)
  refine ⟨y*b, ⟨hu, hx, hy⟩, ?_⟩
  rintro u ⟨_, _, hy'⟩
  exact ((eq_div_iff hb).mp hy').symm

abbrev Triple (α : Type) := Fin 3 → α

def boundary (a u : Triple ℝ) : Matrix (Fin 3) (Fin 3) ℂ :=
  !![-(u 0 : ℂ)/a 0, 0, (u 2 : ℂ)/a 0;
     (u 0 : ℂ)/a 1, -(u 1 : ℂ)/a 1, 0;
     0, (u 1 : ℂ)/a 2, -(u 2 : ℂ)/a 2]

def flux (u : Triple ℝ) (y : Triple ℂ) (i : Fin 3) : ℂ := u i * y i

theorem action (a u : Triple ℝ) (y : Triple ℂ) :
    boundary a u *ᵥ y =
      ![(flux u y 2 - flux u y 0) / a 0, (flux u y 0 - flux u y 1) / a 1,
        (flux u y 1 - flux u y 2) / a 2] := by
  funext i
  fin_cases i <;> simp [boundary, Matrix.mulVec_apply_eq_sum, Fin.sum_univ_succ,
    flux] <;> ring

variable {a u : Triple ℝ} {y : Triple ℂ}

theorem common (ha : ∀ i, 0 < a i) (h : boundary a u *ᵥ y = 0) :
    ∀ i, flux u y i = flux u y 0 := by
  rw [action] at h
  have cancel (i : Fin 3) (z : ℂ) (hz : z / a i = 0) : z = 0 :=
    (div_eq_zero_iff.mp hz).resolve_right (Complex.ofReal_ne_zero.mpr (ha i).ne')
  have h2 := sub_eq_zero.mp (cancel 0 (flux u y 2 - flux u y 0) (congrFun h 0))
  have h1 := sub_eq_zero.mp (cancel 1 (flux u y 0 - flux u y 1) (congrFun h 1))
  intro i
  fin_cases i
  · rfl
  · exact h1.symm
  · exact h2

theorem kernel_iff (ha : ∀ i, 0 < a i) (hu : ∀ i, 0 < u i) :
    boundary a u *ᵥ y = 0 ↔ ∃ v : ℂ, ∀ i, y i = v / u i := by
  have hn (i : Fin 3) := Complex.ofReal_ne_zero.mpr (hu i).ne'
  constructor
  · intro h
    refine ⟨flux u y 0, fun i => (eq_div_iff (hn i)).mpr ?_⟩
    rw [mul_comm]
    exact common ha h i
  · rintro ⟨v, hv⟩
    have h (i : Fin 3) : flux u y i = v := by
      rw [flux, hv i, mul_div_cancel₀ _ (hn i)]
    rw [action]
    funext i
    fin_cases i <;> simp [h]

theorem inverse (ha : ∀ i, 0 < a i) (hu : ∀ i, 0 < u i)
    (hy : y ≠ 0) (h : boundary a u *ᵥ y = 0) :
    ∃! v : ℂ, v ≠ 0 ∧ ∀ i, y i = v / u i := by
  obtain ⟨v, hv⟩ := (kernel_iff ha hu).mp h
  have hn : v ≠ 0 := by
    intro hz
    apply hy
    funext i
    rw [hv, hz, zero_div]
    rfl
  refine ⟨v, ⟨hn, hv⟩, ?_⟩
  rintro w ⟨_, hw⟩
  have h0 := Complex.ofReal_ne_zero.mpr (hu 0).ne'
  exact ((eq_div_iff h0).mp (hw 0)).symm.trans ((eq_div_iff h0).mp (hv 0))

end

#print axioms row
#print axioms action
#print axioms common
#print axioms kernel_iff
#print axioms inverse

end Inverse336
