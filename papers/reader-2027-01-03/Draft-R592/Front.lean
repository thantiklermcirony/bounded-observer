import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Basic.Real.Basic
/- Selected algebra for the one-probe and common-front arguments. -/
namespace Front
variable {V : Type*} [Add V]

theorem polarize (C : V → V → V → ℝ)
    (sym : ∀ a b c, C a b c = C a c b)
    (add1 : ∀ a b c d, C (a+b) c d = C a c d + C b c d)
    (add2 : ∀ a b c d, C a (b+c) d = C a b d + C a c d)
    (add3 : ∀ a b c d, C a b (c+d) = C a b c + C a b d)
    (diagonal : ∀ a b, C a b a = C b a a)
    (x y z : V) : C x y z = C y x z := by
  have e (a b c : V) : C a b c + C c b a = 2 * C b a c := by
    have h := diagonal (a+c) b
    rw [add1,add2,add3,add3,add3,add3] at h
    linarith [diagonal a b, diagonal c b, sym b c a]
  linarith [e x y z, e y x z, sym z x y]

theorem tangent (a b r : ℝ) (hr : r ≠ 0) (h : a*r = b*r) : a=b :=
  mul_right_cancel₀ hr h

def wave (m a b c x y z r s t u v w : ℝ) :=
    m + a*u^2 + b*v^2 + c*w^2 + 2*(x*u+y*v+z*w+r*u*v+s*u*w+t*v*w)

theorem nine (m a b c x y z r s t : ℝ)
    (hf : let q := wave m a b c x y z r s t
          q 1 0 0=0 ∧ q (-1) 0 0=0 ∧ q 0 1 0=0 ∧ q 0 (-1) 0=0 ∧
          q 0 0 1=0 ∧ q 0 0 (-1)=0 ∧ q (3/5) (4/5) 0=0 ∧
          q (3/5) 0 (4/5)=0 ∧ q 0 (3/5) (4/5)=0) :
    a = -m ∧ b = -m ∧ c = -m ∧ x=0 ∧ y=0 ∧ z=0 ∧ r=0 ∧ s=0 ∧ t=0 := by
  dsimp [wave] at hf
  rcases hf with ⟨h1,h2,h3,h4,h5,h6,h7,h8,h9⟩
  constructor
  · linarith
  exact ⟨by linarith,by linarith,by linarith,by linarith,by linarith,
         by linarith,by linarith,by linarith⟩

theorem front_determinant (a b c : ℝ) :
    (c*b*a + b*c*a) * (-c)*(-b)*(-a) = -2*(a*b*c)^2 := by ring

theorem running (a b h rate : ℝ) (hb : b ≠ 0)
    (codazzi : rate=h*(a-b)) : rate/b = h*(a/b-1) := by
  rw [codazzi]
  field_simp

theorem uniform (a b h rate : ℝ) (hb : b ≠ 0)
    (codazzi : rate=h*(a-b)) (same : a/b=1) : rate=0 := by
  have e := (div_eq_one_iff_eq hb).mp same
  rw [codazzi, e, sub_self, mul_zero]

theorem density (b h y p rho xdot rhodot : ℝ)
    (rate : xdot = 2*h*y) (response : rho+p = -2*b*y)
    (energy : rhodot = -3*h*(rho+p)) : rhodot=3*b*xdot := by
  rw [energy,response,rate]
  ring

theorem timing (s t : ℝ) :
    (s^2+t^2)/2-((s+t)/2)^2 = (s-t)^2/4 := by ring
end Front
#print axioms Front.polarize
#print axioms Front.tangent
#print axioms Front.nine
#print axioms Front.front_determinant
#print axioms Front.running
#print axioms Front.uniform
#print axioms Front.density
#print axioms Front.timing
