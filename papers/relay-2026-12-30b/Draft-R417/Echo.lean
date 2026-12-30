import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Echo417

variable {E : Type*} [AddCommGroup E] [Module ℂ E]

theorem midway (U P : E →ₗ[ℂ] E) (v : E) (a b : ℂ)
    (one : P (U v) = a • v) (two : P (U (U v)) = b • v) :
    P (U (U v - (2 : ℂ) • P (U v))) = (b - 2*a^2) • v := by
  rw [map_sub, map_sub, two, one, map_smul, map_smul, map_smul, map_smul, one,
    sub_smul, smul_smul, smul_smul]
  congr 2
  ring

theorem diagonal (a b : ℂ) :
    4 * (a^2 * star b).re =
      Complex.normSq b + 4 * (Complex.normSq a)^2 - Complex.normSq (b - 2*a^2) := by
  simp [Complex.normSq_apply, pow_two, Complex.mul_re, Complex.mul_im]
  ring

theorem ambiguity (u v : ℂ) (hr : u.re = v.re)
    (hn : Complex.normSq u = Complex.normSq v) : u = v ∨ u = star v := by
  simp only [Complex.normSq_apply, hr] at hn
  have h : (u.im - v.im)*(u.im + v.im) = 0 := by nlinarith
  rcases mul_eq_zero.mp h with h|h
  · exact Or.inl (Complex.ext hr (sub_eq_zero.mp h))
  · right
    apply Complex.ext
    · simpa using hr
    · simpa using eq_neg_of_add_eq_zero_left h

end Echo417

#print axioms Echo417.midway
#print axioms Echo417.diagonal
#print axioms Echo417.ambiguity
