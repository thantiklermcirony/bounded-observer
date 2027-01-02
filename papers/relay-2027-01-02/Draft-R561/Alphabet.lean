import Mathlib.Algebra.Star.Basic
import Mathlib.Algebra.Ring.Basic
import Mathlib.Tactic.NoncommRing

namespace Alphabet
variable {A I : Type*} [Ring A] [StarRing A] {f : I → A}

def SymmetricTriple (f : I → A) : Prop :=
  ∀ i j k, f i * star (f j) * f k = f k * star (f j) * f i

theorem dual (h : SymmetricTriple f) :
    SymmetricTriple (fun i => star (f i)) := by
  intro i j k
  have e := congrArg star (h k j i)
  simp only [star_mul, star_star, ← mul_assoc] at e
  simp only [star_star]
  exact e

theorem right (h : SymmetricTriple f) (i j k l : I) :
    f i * star (f j) * (f k * star (f l)) =
    f k * star (f l) * (f i * star (f j)) := by
  have e := dual h j i l
  simp only [star_star] at e
  rw [← mul_assoc, h i j k]
  simp only [mul_assoc] at *
  rw [e]

theorem left (h : SymmetricTriple f) (i j k l : I) :
    star (f i) * f j * (star (f k) * f l) =
    star (f k) * f l * (star (f i) * f j) := by
  simpa only [star_star] using right (dual h) i j k l

theorem normal_pair (h : SymmetricTriple f) (i j : I) :
    star (f i) * f j * star (star (f i) * f j) =
    star (star (f i) * f j) * (star (f i) * f j) := by
  rw [star_mul, star_star]
  exact left h i j j i

theorem commutator_square (u v : A) :
    star (u-v) * (u-v) =
      star u * u + star v * v - (star u * v + star v * u) := by
  rw [star_sub]
  noncomm_ring

end Alphabet
#print axioms Alphabet.dual
#print axioms Alphabet.right
#print axioms Alphabet.left
#print axioms Alphabet.normal_pair
#print axioms Alphabet.commutator_square
