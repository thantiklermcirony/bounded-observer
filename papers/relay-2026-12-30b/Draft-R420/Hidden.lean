import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Hidden420

def radius (u d r : ℝ) := (d-u)^2+r^2

theorem difference (u d r : ℝ) :
    radius u d r = radius 0 d r - 2*u*d+u^2 := by
  unfold radius
  ring

theorem decoded (d r : ℝ) :
    (radius 0 d r + 1 - radius 1 d r)/2=d := by
  unfold radius
  ring

theorem twoCenters (u v d r e s : ℝ) (huv : u ≠ v)
    (hr : 0 < r) (hs : 0 < s)
    (a : radius u d r = radius u e s)
    (b : radius v d r = radius v e s) : d=e ∧ r=s := by
  unfold radius at a b
  have mul : (u-v)*(d-e) = 0 := by linarith
  have eq : d=e := sub_eq_zero.mp ((mul_eq_zero.mp mul).resolve_left (sub_ne_zero.mpr huv))
  subst e
  have q : (r+s)*(r-s)=0 := by linarith
  exact ⟨rfl,sub_eq_zero.mp ((mul_eq_zero.mp q).resolve_left (by linarith))⟩

theorem avoids (u v d r e s : ℝ) (hr : 0 < r) (hs : 0 < s)
    (h : d ≠ e ∨ r ≠ s)
    (a : radius u d r = radius u e s)
    (b : radius v d r = radius v e s) : u=v := by
  by_contra hne
  obtain ⟨h₁,h₂⟩ := twoCenters u v d r e s hne hr hs a b
  exact h.elim (fun hd => hd h₁) (fun hd => hd h₂)

theorem oneSide (u d e r : ℝ) (hd : d<u) (he : e<u)
    (a : radius u d r = radius u e r) : d=e := by
  unfold radius at a
  have q : (d+e-2*u)*(d-e)=0 := by linarith
  exact sub_eq_zero.mp ((mul_eq_zero.mp q).resolve_left (by linarith))

end Hidden420

#print axioms Hidden420.difference
#print axioms Hidden420.decoded
#print axioms Hidden420.twoCenters
#print axioms Hidden420.avoids
#print axioms Hidden420.oneSide
