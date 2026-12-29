import Mathlib.Algebra.Ring.Basic
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! R399. Tests of locality in the physical bit interpretation. -/

namespace Local399

variable {R : Type*} [Ring R]

def bracket (H X : R) := H*X - X*H

theorem oneStep (H A Z : R) (h : (H - A)*Z = Z*(H - A))
    (hz : Z * A = -(A * Z)) :
    bracket H Z = 2 * (A * Z) := by
  rw [sub_mul, mul_sub, hz, sub_neg_eq_add, sub_eq_iff_eq_add] at h
  unfold bracket
  rw [h]
  noncomm_ring

theorem twoStep (H A Z s : R) (h : (H - A)*Z = Z*(H - A))
    (hz : Z * A = -(A * Z)) (ha : H * A = A * H) (hs : A * A = s) :
    bracket H (bracket H Z) = 4 * (s * Z) := by
  have q := oneStep H A Z h hz
  unfold bracket at q
  rw [oneStep H A Z h hz]
  unfold bracket
  calc
    _ = 2 * ((H * A) * Z - A * (Z * H)) := by noncomm_ring
    _ = 2 * (A * (H * Z - Z * H)) := by rw [ha]; noncomm_ring
    _ = 4 * (s * Z) := by rw [q, ← hs]; noncomm_ring

def nested (H Z : R) : ℕ → R
  | 0 => Z
  | n + 1 => bracket H (nested H Z n)

theorem noRelay (H A Z B : R) (h : Commute (H-A) Z) (ha : Commute H A)
    (hb : Commute B Z) (hc : Commute B A) (n : ℕ) :
    Commute (H-A) (nested H Z n) ∧ Commute B (nested H Z n) := by
  induction n with
  | zero => exact ⟨h, hb⟩
  | succ n ih =>
    have ea : Commute (H-A) A := ha.sub_left (Commute.refl A)
    have eq : nested H Z (n+1) = A * nested H Z n - nested H Z n * A := by
      rw [nested, bracket, sub_eq_sub_iff_sub_eq_sub, ← sub_mul, ← mul_sub]
      exact ih.1
    rw [eq]
    exact ⟨(ea.mul_right ih.1).sub_right (ih.1.mul_right ea),
      (hc.mul_right ih.2).sub_right (ih.2.mul_right hc)⟩

section Coefficients
variable {F : Type*} [CommRing F] [IsDomain F]

theorem forcedNeighbour (a c u v : F) (hu : u ≠ 0)
    (h : a*v = c*u) (hc : c ≠ 0) : v ≠ 0 := by
  intro z
  rw [z, mul_zero] at h
  exact mul_ne_zero hc hu h.symm

theorem noTriangle (a b c d e f : F)
    (hc : c ≠ 0) (he : e ≠ 0) (h : a ≠ b) (hh : a ≠ -b)
    (h1 : a*d = c*b) (h2 : b*f = e*a) (h3 : d*e = f*c) :
    False := by
  have h4 : c*(a*f-b*e) = 0 := by linear_combination e*h1 - a*h3
  have h5 := (mul_eq_zero.mp h4).resolve_left hc
  have h6 : e*((a-b)*(a+b)) = 0 := by linear_combination b*h5 - a*h2
  exact mul_ne_zero he (mul_ne_zero (sub_ne_zero.mpr h)
    (fun z => hh (eq_neg_of_add_eq_zero_left z))) h6

end Coefficients
end Local399

#print axioms Local399.oneStep
#print axioms Local399.twoStep
#print axioms Local399.noRelay
#print axioms Local399.forcedNeighbour
#print axioms Local399.noTriangle
