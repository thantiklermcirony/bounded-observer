import Inside
import Mathlib.Tactic.Linarith

namespace Inside518.Mirror

variable {V : Type*} [AddCommGroup V] [Module ℝ V]

def Frame (C : Set V) (w a b c : V) : Prop :=
  w+a+b+c ∈ C ∧ w+a-b-c ∈ C ∧ w-a+b-c ∈ C ∧ w-a-b+c ∈ C

noncomputable def paired (M : V →ₗ[ℝ] V →ₗ[ℝ] ℝ) (w x y : V) : ℝ :=
  (M (w+x) (w-y) + M (w-x) (w+y))/2

noncomputable def game (M : V →ₗ[ℝ] V →ₗ[ℝ] ℝ)
    (w a b c d f g : V) : ℝ :=
  (paired M w a a + paired M w b b + paired M w c c +
    paired M w d d + paired M w f (-f) + paired M w g g)/6

section Device
variable {W : Type*} [NormedAddCommGroup W] [NormedSpace ℝ W]
    [FiniteDimensional ℝ W] (D : Inside514.Device W)

noncomputable def afterStep (T : W →ₗ[ℝ] W) : W →ₗ[ℝ] W →ₗ[ℝ] ℝ :=
  { toFun := fun x => D.t.comp (D.j (T x))
    map_add' := by intro x y; ext z; simp
    map_smul' := by intro x t; ext z; simp }

end Device
end Inside518.Mirror

namespace Inside518.Bridge
open Inside518.Mirror

variable {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]
    (D : Inside514.Device V)

def Calibration (w B : V) : Prop :=
  D.t B = 1 ∧ D.j w B = (1/4 : ℝ) • B ∧ D.j B B = B

end Inside518.Bridge
