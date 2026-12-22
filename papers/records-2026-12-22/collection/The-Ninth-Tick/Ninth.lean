import Mathlib.Basic.Real.Basic
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- The geometry of the two histories in Ninth.md. -/
namespace Ninth

/-- The selected bin has precisely one lap of each length. -/
theorem only_two {n u v : ℕ} (h : 2 ≤ n) (e : u*n+v*(n+1)=2*n+1) :
    u = 1 ∧ v = 1 := by
  have lo : 2 ≤ u+v := by
    by_contra! s
    have a := Nat.mul_le_mul_right (n+1) (show u+v ≤ 1 by omega)
    nlinarith
  have hi : u+v ≤ 2 := by
    by_contra! s
    have a := Nat.mul_le_mul_right n (show 3 ≤ u+v by omega)
    nlinarith
  have a := congrArg (fun z : ℕ => z*n) (show u+v=2 by omega)
  change (u+v)*n = 2*n at a
  rw [Nat.add_mul] at a
  rw [Nat.mul_add, Nat.mul_one] at e
  omega

/-- U=(a,b) and V=(c,d) need not even be unit vectors for this bound. -/
theorem phase_bound (a b c d : ℝ) :
    ((a-c)^2+(b-d)^2)/16 ≤ (((1-a)^2+b^2)/4+((1-c)^2+d^2)/4)/2 := by
  nlinarith only [sq_nonneg (2-a-c),sq_nonneg (b+d)]

theorem order_contrast (r s : ℝ) (h : r^2+s^2=1) :
    ((r-(-r))^2+(s-(-s))^2)/16 = 1/4 := by
  nlinarith only [h]

theorem five : 20 * Nat.choose 40 5 ≤ Nat.choose 80 5 := by decide
theorem four : Nat.choose 80 4 < 20 * Nat.choose 40 4 := by decide

end Ninth
