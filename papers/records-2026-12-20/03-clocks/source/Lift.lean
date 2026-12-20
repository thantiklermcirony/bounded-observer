import Mathlib

/-!
# Endpoint transport and the derivative of a lift

Finite transport uses a family of equivalences with a common reference space.
The infinitesimal identity uses a C² map and two differentiable vector fields
at the point in question. These are conditional statements. No embedding of a
particular physical theory into these hypotheses is asserted.
-/

noncomputable section
namespace MovingLift

section Transport

variable {Y X Z : Type*} (R : Y → X ≃ Z)

/-- Coordinates at b of the same reference state given in coordinates at a. -/
def transport (a b : Y) : Z ≃ Z := (R a).symm.trans (R b)

theorem transport_same (a : Y) : transport R a a = Equiv.refl Z := by
  ext z
  simp [transport]

theorem transport_comp (a b c : Y) :
    (transport R a b).trans (transport R b c) = transport R a c := by
  ext z
  simp [transport]

/-- A finite list of intermediate configurations, with prescribed endpoints. -/
def along (a : Y) (points : List Y) (b : Y) : Z ≃ Z :=
  match points with
  | [] => transport R a b
  | c :: cs => (transport R a c).trans (along c cs b)

theorem path_independent (a b : Y) (points : List Y) :
    along R a points b = transport R a b := by
  induction points generalizing a with
  | nil => rfl
  | cons c cs ih => rw [along, ih, transport_comp]

theorem closed_path (a : Y) (points : List Y) :
    along R a points a = Equiv.refl Z := by
  rw [path_independent, transport_same]

end Transport

section Derivatives

variable {E F : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
  [NormedAddCommGroup F] [NormedSpace ℝ F]
  {R : E → F} {V W : E → E} {y : E}

def lift (R : E → F) (V : E → E) (z : E) : F := fderiv ℝ R z (V z)

/-- Product rule for the field obtained by evaluating DR on V. -/
theorem lift_derivative (hR : ContDiffAt ℝ 2 R y)
    (hV : DifferentiableAt ℝ V y) (w : E) :
    fderiv ℝ (lift R V) y w =
      fderiv ℝ R y (fderiv ℝ V y w) + fderiv ℝ (fderiv ℝ R) y w (V y) := by
  have c1 : ContDiffAt ℝ 1 (fderiv ℝ R) y := hR.fderiv_right (by norm_num)
  have d := (c1.differentiableAt (by norm_num)).hasFDerivAt
  unfold lift
  rw [(d.clm_apply hV.hasFDerivAt).fderiv]
  rfl

/-- The convention is D(lift V)[W] minus D(lift W)[V]. The two Hessian
terms cancel by symmetry of the second Frechet derivative for a C² map. -/
theorem lift_commutator (hR : ContDiffAt ℝ 2 R y)
    (hV : DifferentiableAt ℝ V y) (hW : DifferentiableAt ℝ W y) :
    fderiv ℝ (lift R V) y (W y) - fderiv ℝ (lift R W) y (V y) =
      fderiv ℝ R y (fderiv ℝ V y (W y) - fderiv ℝ W y (V y)) := by
  have sym : IsSymmSndFDerivAt ℝ R y := hR.isSymmSndFDerivAt (by simp)
  rw [lift_derivative hR hV, lift_derivative hR hW, sym (W y) (V y),
    add_sub_add_right_eq_sub, map_sub]

end Derivatives

#print axioms transport_same
#print axioms transport_comp
#print axioms path_independent
#print axioms closed_path
#print axioms lift_derivative
#print axioms lift_commutator

end MovingLift
