import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Basic.Real.Basic

/- A pressure variation is an arbitrary symmetric matrix. If every
   contraction with the tangential gradient lies in a proper subspace,
   a nonzero annihilating row would kill every possible column. -/
namespace Patch

theorem pressure (a b c x y z : ℝ) :
    ∃ u v w r s t : ℝ, u-(u+v+w)=a ∧ v-(u+v+w)=b ∧ w-(u+v+w)=c ∧
                         r=x ∧ s=y ∧ t=z := by
  refine ⟨a-(a+b+c)/2,b-(a+b+c)/2,c-(a+b+c)/2,x,y,z,?_,?_,?_,rfl,rfl,rfl⟩ <;> ring

theorem pair (p q u v : ℝ) (hp : p ≠ 0) (h : p*u=0)
    (k : p*v+q*u=0) : v=0 := by
  have hu := (mul_eq_zero.mp h).resolve_left hp
  rw [hu,mul_zero,add_zero] at k
  exact (mul_eq_zero.mp k).resolve_left hp

theorem patch (a b c x y z : ℝ)
    (nonzero : a ≠ 0 ∨ b ≠ 0 ∨ c ≠ 0)
    (rangeEq : ∀ u v w r s t : ℝ,
        a*(u*x+r*y+s*z) + b*(r*x+v*y+t*z) + c*(s*x+t*y+w*z)=0) :
    x=0 ∧ y=0 ∧ z=0 := by
  have hx : a*x=0 := by linarith [rangeEq 1 0 0 0 0 0]
  have hy : b*y=0 := by linarith [rangeEq 0 1 0 0 0 0]
  have hz : c*z=0 := by linarith [rangeEq 0 0 1 0 0 0]
  have hxy : a*y+b*x=0 := by linarith [rangeEq 0 0 0 1 0 0]
  have hxz : a*z+c*x=0 := by linarith [rangeEq 0 0 0 0 1 0]
  have hyz : b*z+c*y=0 := by linarith [rangeEq 0 0 0 0 0 1]
  rcases nonzero with h | h | h
  · exact ⟨(mul_eq_zero.mp hx).resolve_left h, pair a b x y h hx hxy, pair a c x z h hx hxz⟩
  · exact ⟨pair b a y x h hy (by linarith), (mul_eq_zero.mp hy).resolve_left h,
           pair b c y z h hy hyz⟩
  · exact ⟨pair c a z x h hz (by linarith), pair c b z y h hz (by linarith),
           (mul_eq_zero.mp hz).resolve_left h⟩

theorem tilt (x t v : ℝ) (hv : v ≠ 0) (hx : x=0) (ht : x=v*t) : t=0 :=
  (mul_eq_zero.mp (ht.symm.trans hx)).resolve_left hv

theorem nonzero (k p g : ℝ) (hp : p ≠ 0) (h : p=k*g) : k ≠ 0 := by
  intro h0
  rw [h0,zero_mul] at h
  exact hp h

end Patch
#print axioms Patch.pressure
#print axioms Patch.pair
#print axioms Patch.patch
#print axioms Patch.tilt
#print axioms Patch.nonzero
