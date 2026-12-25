import Wave
open Gate Moves
open scoped RealInnerProductSpace
noncomputable section
namespace Modes

variable {E V : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
  [NormedAddCommGroup V] [InnerProductSpace ℝ V]
variable (D : Bench E) (P : Moves.Field V)

def rate (x : V) (r : ℝ) (z : V × V) : V × V :=
  (r • P.A x z.2, (-r) • P.A x z.1)

theorem square (h : repeatable D) (x : V) (hx : x ∈ P.U)
    (a : Wave.access D P x) (r : ℝ) (z : V × V) :
    rate P x r (rate P x r z) = (-(r^2)) • z := by
  apply Prod.ext
  · change r • (P.A x ((-r) • P.A x z.1)) = (-(r^2)) • z.1
    rw [map_smul,Wave.common D P h x hx a,smul_smul,mul_neg,sq]
  · change (-r) • (P.A x (r • P.A x z.2)) = (-(r^2)) • z.2
    rw [map_smul,Wave.common D P h x hx a,smul_smul,neg_mul,sq]

theorem acceleration (h : repeatable D) (x : V) (hx : x ∈ P.U)
    (a : Wave.access D P x) (r : ℝ) (f g : ℝ → V)
    (df : ∀ t, HasDerivAt f (r • P.A x (g t)) t)
    (dg : ∀ t, HasDerivAt g ((-r) • P.A x (f t)) t) (t : ℝ) :
    HasDerivAt (deriv f) ((-(r^2)) • f t) t ∧
    HasDerivAt (deriv g) ((-(r^2)) • g t) t := by
  have ef : deriv f = fun y => r • P.A x (g y) := funext fun y => (df y).deriv
  have eg : deriv g = fun y => (-r) • P.A x (f y) := funext fun y => (dg y).deriv
  have k := square D P h x hx a r (f t,g t)
  have k1 : r • P.A x ((-r) • P.A x (f t)) = (-(r^2)) • f t := congrArg Prod.fst k
  have k2 : (-r) • P.A x (r • P.A x (g t)) = (-(r^2)) • g t := congrArg Prod.snd k
  rw [ef,eg,← k1,← k2]
  exact ⟨((P.A x).hasFDerivAt.comp_hasDerivAt t (dg t)).const_smul r,
    ((P.A x).hasFDerivAt.comp_hasDerivAt t (df t)).const_smul (-r)⟩

end Modes
#print axioms Modes.square
#print axioms Modes.acceleration
