import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

namespace Budget488

theorem extremalMass (a b x y z : ℝ)
    (tot : x+y+z=1) (left : a ≤ x+y) (right : b ≤ y+z) :
    a+b-1 ≤ y := by
  linarith

theorem curvature (r b z y p q : ℝ)
    (r0 : 0 ≤ r) (bounds : r^2 ≤ b) (up : b ≤ r)
    (hz : 0 ≤ z) (hy : y=2*z-z^2) (y0 : 0 ≤ y)
    (hq : q=r*y) (pq : q ≤ p) (low : 2*p ≤ 1) :
    (1-2*p)*q^2*(1-r) ≤ 4*((1-p-q)*(r-b)*z^2+(b-r^2)*y^2) := by
  have g : 0 ≤ 1-2*p := by linarith
  have q0 : 0 ≤ q := by rw [hq]; exact mul_nonneg r0 y0
  have w : y^2 ≤ 4*z^2 := by nlinarith [sq_nonneg z]
  have i : 0 ≤ 1-p-q := by linarith
  have j := mul_le_mul_of_nonneg_left w (mul_nonneg i (sub_nonneg.mpr up))
  have u := mul_le_mul_of_nonneg_right
    (show 1-2*p ≤ 1-p-q by linarith) (mul_nonneg (sub_nonneg.mpr up) (sq_nonneg y))
  have v := mul_le_mul_of_nonneg_right
    (show 1-2*p ≤ 4 by linarith) (mul_nonneg (sub_nonneg.mpr bounds) (sq_nonneg y))
  have l : (1-2*p)*q^2*(1-r) ≤ (1-2*p)*(r-r^2)*y^2 := by
    rw [hq]
    have e := mul_nonneg (mul_nonneg g r0) (mul_nonneg (sq_nonneg (1-r)) (sq_nonneg y))
    nlinarith
  linarith

theorem afterFirst (k : ℕ) (u v : List Bool → ℝ)
    (start : u [] = 1 ∧ v [] = 1)
    (next : ∀ x : List Bool, x.length+1 < k → u x = 1 → v x = 1 →
      ∀ b : Bool, (u (b::x)=1 ∨ v (b::x)=1) ∧
        u (b::x)+(1-v (b::x))=1) :
    ∀ x : List Bool, x.length < k → u x=1 ∧ v x=1 := by
  intro x
  induction x with
  | nil => exact fun _ => start
  | cons b x ih =>
    intro hx
    rw [List.length_cons] at hx
    obtain ⟨hu,hv⟩ := ih (by omega)
    obtain ⟨hs,hd⟩ := next x hx hu hv b
    rcases hs with h|h <;> constructor <;> linarith

theorem overload (k : ℕ) (v : ℝ) (amp : v*(2:ℝ)^(k+1)=(2:ℝ)^(k+1)-2) :
    1-v^2=2/(2:ℝ)^k - 1/((2:ℝ)^k)^2 := by
  rw [pow_succ] at amp
  have nz : (2:ℝ)^k ≠ 0 := pow_ne_zero _ (by norm_num)
  have eq : v = 1 - 1/(2:ℝ)^k := by
    apply (mul_right_cancel₀ nz)
    rw [sub_mul,div_mul_cancel₀ _ nz]
    linarith
  rw [eq]
  rw [show 1/((2:ℝ)^k)^2 = (1/(2:ℝ)^k)^2 by rw [div_pow,one_pow]]
  ring

end Budget488

#print axioms Budget488.extremalMass
#print axioms Budget488.curvature
#print axioms Budget488.afterFirst
#print axioms Budget488.overload
