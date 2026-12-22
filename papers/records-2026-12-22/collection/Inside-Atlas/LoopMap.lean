import ReachLaw
noncomputable section
open Matrix InsideKernel.Reconstruction QuietLift LocalMeter PathTime ConeOrbit
open scoped ComplexOrder
namespace LoopMap

variable {M : Type*} [Monoid M] [StarMul M] {n : ℕ}
  {f : M → ℂ} {Q : QuantumWeb M n}

def push (a b : M) := a*b*star a
def difference (f : M → ℂ) (x y : M) :=
  f (star x*x) - f (star x*y) - f (star y*x) + f (star y*y)
def clash (f : M → ℂ) (x y : M) := difference f (x*y) (y*x) ≠ 0
def turns (f : M → ℂ) (x : M) :=
  difference f (star x*x) 1 = 0 ∧ difference f (x*star x) 1 = 0

abbrev Shows (f : M → ℂ) (Q : QuantumWeb M n) := ∀ x, (Q.act x).trace = f x

theorem zero (h : Shows f Q) (x y : M) :
    difference f x y = 0 ↔ Q.act x = Q.act y := by
  rw [← sub_eq_zero (a:=Q.act x),← Matrix.trace_conjTranspose_mul_self_eq_zero_iff,
    conjTranspose_sub,Matrix.sub_mul,Matrix.mul_sub,Matrix.mul_sub,
    Matrix.trace_sub,Matrix.trace_sub,Matrix.trace_sub,← Q.echo,← Q.echo,
    ← map_mul,← map_mul,← map_mul,← map_mul,h,h,h,h]
  unfold difference
  ring_nf

theorem conflict (h : Shows f Q) (x y : M) :
    clash f x y ↔ Q.act x * Q.act y ≠ Q.act y * Q.act x := by
  rw [clash, ne_eq,zero h,map_mul,map_mul]

theorem tick (h : Shows f Q) {x : M} (u : turns f x) : legal (Q.act x) := by
  simpa only [legal,turns,zero h,map_mul,map_one,Q.echo] using u

theorem image (Q : QuantumWeb M n) (x y : M) :
    Q.act (push x y) = act (Q.act x) (Q.act y) := by
  rw [push,map_mul,map_mul,Q.echo]
  rfl

theorem moveAcross {A B U : Sq (Fin n)} (u : legal U) :
    act U A * B = B * act U A ↔ A * act Uᴴ B = act Uᴴ B * A := by
  have pull {X Y V : Sq (Fin n)} (a : legal V)
      (b : act V X * Y = Y * act V X) : X * act Vᴴ Y = act Vᴴ Y * X := by
    have t := congrArg (fun z => Vᴴ*z*V) b
    have l : Vᴴ * act V X = X * Vᴴ := by
      rw [act,← Matrix.mul_assoc,← Matrix.mul_assoc,a.1,Matrix.one_mul]
    have m : act V X * V = V * X := by
      rw [act,Matrix.mul_assoc (V*X),a.1,Matrix.mul_one]
    change Vᴴ*(act V X * Y)*V=Vᴴ*(Y*act V X)*V at t
    rw [← Matrix.mul_assoc Vᴴ,l,Matrix.mul_assoc Vᴴ,Matrix.mul_assoc Y,m] at t
    simpa only [act,conjTranspose_conjTranspose,Matrix.mul_assoc] using t
  constructor
  · exact pull u
  · intro t
    have z := (pull (back u) t.symm).symm
    rwa [conjTranspose_conjTranspose] at z

theorem transpose (h : Shows f Q) {w : M} (l : turns f w) (x y : M) :
    clash f (push w x) y ↔ clash f x (push (star w) y) := by
  rw [conflict h,conflict h,image,image,Q.echo,ne_eq,ne_eq,moveAcross (tick h l)]

end LoopMap

#print axioms LoopMap.zero
#print axioms LoopMap.conflict
#print axioms LoopMap.tick
#print axioms LoopMap.image
#print axioms LoopMap.moveAcross
#print axioms LoopMap.transpose
