import Mathlib
namespace HiddenWidth
-- Four times the eigenvalues, after the common scalar is removed.
theorem separated (a b c d : ℤ) (u : a < b) (v : c < d) :
    6 ≤ (4*b+1) - (4*c-1) ∨ 6 ≤ (4*d-1) - (4*a+1) := by
  omega

-- On either parity tetrahedron absorb its sign into the z coefficient.
theorem affine {E : Type} [AddCommGroup E] [Module ℝ E] (a b c d : E)
    (h1 : a+b+c+d=0) (h2 : a+b-c-d=0)
    (h3 : a-b+c-d=0) (h4 : a-b-c+d=0) :
    a=0 ∧ b=0 ∧ c=0 ∧ d=0 := by
  have w : (4:ℝ) ≠ 0 := by norm_num
  have ha : (4:ℝ) • a=0 := by
    rw [show (4:ℝ) • a = (a+b+c+d)+(a+b-c-d)+(a-b+c-d)+(a-b-c+d) by module]
    simp [h1,h2,h3,h4]
  have hb : (4:ℝ) • b=0 := by
    rw [show (4:ℝ) • b = (a+b+c+d)+(a+b-c-d)-(a-b+c-d)-(a-b-c+d) by module]
    simp [h1,h2,h3,h4]
  have hc : (4:ℝ) • c=0 := by
    rw [show (4:ℝ) • c = (a+b+c+d)-(a+b-c-d)+(a-b+c-d)-(a-b-c+d) by module]
    simp [h1,h2,h3,h4]
  have hd : (4:ℝ) • d=0 := by
    rw [show (4:ℝ) • d = (a+b+c+d)-(a+b-c-d)-(a-b+c-d)+(a-b-c+d) by module]
    simp [h1,h2,h3,h4]
  exact ⟨(smul_eq_zero.mp ha).resolve_left w, (smul_eq_zero.mp hb).resolve_left w,
         (smul_eq_zero.mp hc).resolve_left w, (smul_eq_zero.mp hd).resolve_left w⟩

theorem endpoint (x y z m : ℤ) (hx : x=1 ∨ x= -1) (hy : y=1 ∨ y= -1)
    (hz : z=1 ∨ z= -1) (hm : m=1 ∨ m= -1) :
    (x*m + y + z*m + x*y*z) % 4 = 0 ∧ -3 ≤ x*m+y+z*m ∧ x*m+y+z*m ≤ 3 := by
  rcases hx with rfl|rfl <;> rcases hy with rfl|rfl <;>
    rcases hz with rfl|rfl <;> rcases hm with rfl|rfl <;> norm_num
end HiddenWidth
#print axioms HiddenWidth.separated
#print axioms HiddenWidth.affine
#print axioms HiddenWidth.endpoint
