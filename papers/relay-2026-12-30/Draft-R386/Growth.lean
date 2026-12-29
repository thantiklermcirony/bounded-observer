import Mathlib

/-! The real form of the growth walk, after removing the phase per added cell. -/
namespace Growth386
open Real
open scoped RealInnerProductSpace
noncomputable section
variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
variable (H X Y : V →ₗ[ℝ] V) (v : V) (m : ℕ)

def step (j : ℕ) : V := (X ^ j) v

theorem add_cell (j : ℕ) : step X v (j+1) = X (step X v j) := by
  simp [step,pow_succ']

theorem grade (rise : ∀ x, H (X x) = X (H x) + X x)
    (empty : H v = 0) (j : ℕ) :
    H (step X v j) = (j:ℝ) • (step X v j) := by
  induction j with
  | zero => simp [step,empty]
  | succ j ih =>
    rw [add_cell,rise,ih,map_smul,Nat.cast_succ,add_smul,one_smul]

theorem lower (rise : ∀ x, H (X x) = X (H x) + X x)
    (empty : H v = 0)
    (comm : ∀ x, Y (X x) = X (Y x) + (m:ℝ) • x - (2:ℝ) • H x)
    (start : Y v = 0) (j : ℕ) :
    Y (step X v (j+1)) = (((j:ℝ)+1)*(m-j)) • step X v j := by
  induction j with
  | zero =>
    rw [add_cell,comm]
    simp [step,start,empty]
  | succ j ih =>
    rw [add_cell X v (j+1),comm,ih,map_smul,grade H X v rise empty,
        ← add_cell,Nat.cast_succ]
    module

theorem mass (rise : ∀ x, H (X x) = X (H x) + X x)
    (empty : H v = 0)
    (comm : ∀ x, Y (X x) = X (Y x) + (m:ℝ) • x - (2:ℝ) • H x)
    (start : Y v = 0)
    (adj : ∀ x y, ⟪X x,y⟫ = ⟪x,Y y⟫) (j : ℕ) :
    ‖step X v (j+1)‖^2 = (((j:ℝ)+1)*(m-j))*‖step X v j‖^2 := by
  rw [← real_inner_self_eq_norm_sq,← real_inner_self_eq_norm_sq]
  conv_lhs => lhs; rw [add_cell]
  rw [adj,lower H X Y v m rise empty comm start,real_inner_smul_right]

theorem last_cell (rise : ∀ x, H (X x) = X (H x) + X x)
    (empty : H v = 0)
    (comm : ∀ x, Y (X x) = X (Y x) + (m:ℝ) • x - (2:ℝ) • H x)
    (start : Y v = 0)
    (adj : ∀ x y, ⟪X x,y⟫ = ⟪x,Y y⟫) :
    step X v (m+1) = 0 := by
  have h := mass H X Y v m rise empty comm start adj m
  simpa using h

end
end Growth386
#print axioms Growth386.add_cell
#print axioms Growth386.grade
#print axioms Growth386.lower
#print axioms Growth386.mass
#print axioms Growth386.last_cell
