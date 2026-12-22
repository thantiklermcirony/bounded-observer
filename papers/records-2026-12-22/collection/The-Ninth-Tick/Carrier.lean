import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- In the balanced case the amplitudes are real. The exact recurrence
   for arms of lengths 4 and 5 stores five successive amplitudes in
   units of 2^(-t), and survival in units of 4^(-t). -/
namespace Carrier

structure Slots where
  a : ℤ
  b : ℤ
  c : ℤ
  d : ℤ
  e : ℤ
  mass : ℤ

def next (v : Slots) : Slots :=
  ⟨-(v.d+v.e), 2*v.a, 2*v.b, 2*v.c, 2*v.d, 4*v.mass-(v.d-v.e)^2⟩

def state : ℕ → Slots
  | 0 => ⟨1,0,0,0,0,1⟩
  | t+1 => next (state t)

def held (v : Slots) : ℤ :=
  2*(v.a^2+v.b^2+v.c^2+v.d^2)+v.e^2

theorem step_balance (v : Slots) (h : held v = 2*v.mass) :
    held (next v) = 2*(next v).mass := by
  unfold held at *
  simp only [next]
  linarith only [h]

theorem balance (t : ℕ) : held (state t) = 2*(state t).mass := by
  induction t with
  | zero => rfl
  | succ t h => exact step_balance _ h

theorem nonnegative (t : ℕ) : 0 ≤ (state t).mass := by
  have h := balance t
  unfold held at h
  linarith only [h,sq_nonneg (state t).a,sq_nonneg (state t).b,
    sq_nonneg (state t).c,sq_nonneg (state t).d,sq_nonneg (state t).e]

theorem decreases (t : ℕ) : (state (t+1)).mass ≤ 4*(state t).mass :=
  sub_le_self _ (sq_nonneg _)

theorem first_escape :
    (state 3).mass = 4^3 ∧ (state 4).mass * 4 = 3*4^4 := by decide

set_option maxRecDepth 6000 in
theorem survival24 : (state 24).mass * 4096 = 983*4^24 := by decide

set_option maxRecDepth 6000 in
theorem survival100 :
    3004*4^100 < (state 100).mass*100000 ∧
    (state 100).mass*100000 < 3005*4^100 := by decide

/-- A fixed reader has access to a finite record i, with joint
    probabilities x i, y i for the two challenges. -/
theorem guess {I : Type} [Fintype I] (x y action : I → ℝ)
    (lo : ∀ i, 0 ≤ action i) (hi : ∀ i, action i ≤ 1) :
    ∑ i, (x i*action i + y i*(1-action i)) ≤ ∑ i, max (x i) (y i) := by
  apply Finset.sum_le_sum
  intro i _
  have e := mul_le_mul_of_nonneg_right (le_max_left (x i) (y i)) (lo i)
  have f := mul_le_mul_of_nonneg_right (le_max_right (x i) (y i)) (sub_nonneg.mpr (hi i))
  linarith only [e,f]

theorem blind (a loss : ℝ) :
    (a + (1-a)*loss + (1-a) + a*loss)/2 = (1+loss)/2 := by ring

theorem robust {r u v : ℝ} (good : r ≥ 99/100)
    (bad1 : u ≤ 203/1000) (bad2 : v ≤ 203/1000)
    {a : ℝ} (lo : 0 ≤ a) (hi : a ≤ 1) :
    (a + (1-a)*u + (1-a) + a*v)/2 + 388/1000 < r := by
  linarith only [good, mul_le_mul_of_nonneg_left bad1 (sub_nonneg.mpr hi),
    mul_le_mul_of_nonneg_left bad2 lo]

end Carrier
