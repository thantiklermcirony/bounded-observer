import Mathlib.Topology.Instances.RealVectorSpace
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
In log volume x let f = log(dt/dx) and g = log(rate). The endpoint
relation is the starting hypothesis. Only the affine step uses continuity.
-/

namespace Pair

def Reciprocal (f g : ℝ → ℝ) : Prop :=
  ∀ x d : ℝ, 0 < d → f (x + d) - f (x - d) = g (x - d) - g x

variable {f g : ℝ → ℝ}

/-- Telescope the g differences across two consecutive windows. -/
theorem repeat_step (h : Reciprocal f g) (x d : ℝ) (hd : 0 < d) :
    f (x + 3 * d) - f (x + 2 * d) = f (x + d) - f x := by
  have p := h x d hd
  have q := h (x + d) d hd
  have r := h (x + d) (2 * d) (by linarith)
  ring_nf at p q r ⊢
  linarith only [p, q, r]

/-- Two half steps remove the alternating freedom of one full step. -/
theorem midpoint (h : Reciprocal f g) (x d : ℝ) :
    f (x + d) + f (x - d) = 2 * f x := by
  have pos (u : ℝ) (hu : 0 < u) : f (x + u) + f (x - u) = 2 * f x := by
    have p := repeat_step h (x - u) (u / 2) (by linarith)
    have q := repeat_step h (x - u / 2) (u / 2) (by linarith)
    ring_nf at p q ⊢
    linarith only [p, q]
  rcases lt_trichotomy d 0 with hd | rfl | hd
  · have p := pos (-d) (by linarith)
    ring_nf at p ⊢
    linarith only [p]
  · simp [two_mul]
  · exact pos d hd

/-- The combination g + 2f is constant without a regularity assumption. -/
theorem invariant (h : Reciprocal f g) (x y : ℝ) :
    g x + 2 * f x = g y + 2 * f y := by
  have ordered (a b : ℝ) (hab : a < b) : g a + 2 * f a = g b + 2 * f b := by
    have p := h b (b - a) (sub_pos.mpr hab)
    have q := midpoint h b (b - a)
    rw [sub_sub_cancel] at p q
    linarith only [p, q]
  rcases lt_trichotomy x y with hxy | rfl | hxy
  · exact ordered x y hxy
  · rfl
  · exact (ordered y x hxy).symm

/-- The slope of g is minus twice that of f, including the constant case. -/
theorem affine_iff (cf : Continuous f) :
    Reciprocal f g ↔ ∃ k : ℝ, ∀ x, f x = f 0 + k * x ∧ g x = g 0 - 2 * k * x := by
  constructor
  · intro h
    let L : ℝ →+ ℝ := {
      toFun := fun x => f x - f 0
      map_zero' := sub_self _
      map_add' := by
        intro x y
        have p := midpoint h ((x + y) / 2) ((x - y) / 2)
        have q := midpoint h ((x + y) / 2) ((x + y) / 2)
        ring_nf at p q ⊢
        linarith only [p, q] }
    have cl : Continuous L := cf.sub continuous_const
    refine ⟨L 1, fun x => ?_⟩
    have a := map_real_smul L cl x 1
    rw [smul_eq_mul, mul_one, smul_eq_mul] at a
    change f x - f 0 = x * L 1 at a
    constructor <;> linarith only [a, invariant h x 0]
  · rintro ⟨k, law⟩ x d _
    rw [(law (x + d)).1, (law (x - d)).1, (law (x - d)).2, (law x).2]
    ring

end Pair

#print axioms Pair.repeat_step
#print axioms Pair.midpoint
#print axioms Pair.invariant
#print axioms Pair.affine_iff
