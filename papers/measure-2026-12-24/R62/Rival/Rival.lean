import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-!
R62: scalar invariants of a two-plane connection metric.
The frame, determinant reduction and geometric assumptions are in README.md.
Here z is the squared curvature of the connection, k the base curvature, m the
squared twist and h the sum of the two squared gradient entries in the matrix.
-/
namespace Rival

noncomputable def char (k z m h x : ℝ) : ℝ :=
  let q := x^2 - m*x - z/4
  ((x^2 - (k-3*m)*x - z)*q - h*x^2)*q

/-- The constant and linear coefficients after reducing the determinant. -/
theorem low_coefficients (k z m h x : ℝ) :
    char k z m h x = -z^3/16 - z^2*(k+5*m)*x/16 +
      x^2*((x^2-(k-3*m)*x-z)*(m^2-z/2-2*m*x+x^2) -
        (k-3*m)*z*m/2+z^2/16+z*m*x/2 - h*(x^2-m*x-z/4)) := by
  unfold char
  ring

noncomputable def invariants (k z m : ℝ) : ℝ × ℝ × ℝ :=
  (k-m, -z^3/16, z^2*(k+5*m)/16)

/-- Uniqueness of the real cube root by sum of squares. -/
theorem equal_cubes {z w : ℝ} (hc : -z^3/16 = -w^3/16) : z = w := by
  have he : (z-w)*((z+w)^2+z^2+w^2)=0 := by linarith only [hc]
  rcases mul_eq_zero.mp he with h | h
  · exact sub_eq_zero.mp h
  · nlinarith only [h,sq_nonneg (z+w),sq_nonneg (z-w),sq_nonneg z,sq_nonneg w]

/-- The three scalar observations determine all three unknowns. -/
theorem unique {k l z w m n : ℝ} (hm : z=0 → m=0) (hn : w=0 → n=0)
    (ha : invariants k z m = invariants l w n) : k=l ∧ z=w ∧ m=n := by
  obtain ⟨ht,hd,hs⟩ := (show k-m=l-n ∧ -z^3/16 = -w^3/16 ∧
    z^2*(k+5*m)/16=w^2*(l+5*n)/16 by simpa [invariants] using ha)
  have hz := equal_cubes hd
  subst w
  by_cases h : z=0
  · have hm' := hm h
    have hn' := hn h
    exact ⟨by linarith only [ht,hm',hn'], rfl, by rw [hm',hn']⟩
  · have hu : k+5*m=l+5*n := mul_left_cancel₀ (pow_ne_zero 2 h)
      (by linarith only [hs])
    exact ⟨by linarith only [ht,hu],rfl,by linarith only [ht,hu]⟩

/-- The inversion with its denominator cleared. -/
theorem inverse (k z m : ℝ) :
    6*z^2*k = 5*z^2*(k-m) + 16*(z^2*(k+5*m)/16) := by ring

/-- The extra condition for a tangent receiver. -/
theorem tangent_test (k m : ℝ) :
    (invariants k (k^2) m).2.1 = -k^6/16 := by
  unfold invariants
  dsimp only
  ring

/-- Unmarked flat total target in screw coordinates, multiplied by D. -/
theorem screw (a r u v t s : ℝ) :
    let D := 1+a^2*r^2
    D*(u^2+r^2*(v+a*t)^2+t^2+s^2) =
      D*(u^2+s^2) + r^2*v^2 + (D*t + a*r^2*v)^2 := by
  dsimp only
  ring

/-- The helix base has positive curvature for nonzero pitch. -/
theorem pitch {a : ℝ} (r : ℝ) (ha : a ≠ 0) : 0 < 3*a^2/(1+a^2*r^2)^2 := by
  positivity

#print axioms low_coefficients
#print axioms equal_cubes
#print axioms unique
#print axioms inverse
#print axioms tangent_test
#print axioms screw
#print axioms pitch

end Rival
