import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NoncommRing

/- Supporting algebra for Ports, Clocks and Grid. The physical hypotheses
   and spectral and norm estimates are proved in the written notes. -/
namespace Frame405

theorem echoSplit (a u f : ℝ) :
    1-(2*(a^2+u^2)-f) = (1-(a+u)^2) + (f-(a-u)^2) := by ring

theorem sharedCost (k h mu gamma R outside iso drift : ℝ)
    (hh : 1 ≤ h) (he : 0 ≤ iso) (ho : 0 ≤ outside) (hd : 0 ≤ drift)
    (law : k*mu^2 - gamma = iso + h*(R+outside) + drift/2) :
    gamma ≤ k*mu^2-h*R ∧
    (gamma = k*mu^2-h*R ↔ iso = 0 ∧ outside = 0 ∧ drift = 0) := by
  have hp := mul_le_mul_of_nonneg_right hh ho
  refine ⟨by linarith, ?_⟩
  constructor
  · intro h0
    exact ⟨by linarith, by linarith, by linarith⟩
  · rintro ⟨a,b,c⟩
    rw [a,b,c] at law
    linarith

theorem incompatible (r : ℝ) (hr : 0 < r) :
    2/3 - 4*r/3 < 2/3 - r/2 := by linarith

/-- Each predicate means that a given energy difference is a period at
    the corresponding time. The hypotheses encode pairs with irrational ratio. -/
theorem threeClocks (p q : ℝ) (a b c : ℝ → Prop)
    (ab : ∀ x, a x → b x → x = 0)
    (ac : ∀ x, a x → c x → x = 0)
    (bc : ∀ x, b x → c x → x = 0)
    (ha : a (p-q) ∨ a (p+q)) (hb : b (p-q) ∨ b (p+q))
    (hc : c (p-q) ∨ c (p+q)) : p^2 = q^2 := by
  have h : p-q = 0 ∨ p+q = 0 := by
    rcases ha with x|x <;> rcases hb with y|y <;> rcases hc with z|z
    · exact .inl (ab _ x y)
    · exact .inl (ab _ x y)
    · exact .inl (ac _ x z)
    · exact .inr (bc _ y z)
    · exact .inl (bc _ y z)
    · exact .inr (ac _ x z)
    · exact .inr (ab _ x y)
    · exact .inr (ab _ x y)
  rcases h with e|e
  · rw [sub_eq_zero.mp e]
  · rw [show p = -q by linarith]
    ring

/-- Abstract row argument. B maps label tuples to the emitted physical state.
    G is the right inverse F* / m. The value function is the known H² / m action. -/
theorem kernelFilter {X Y Z : Type} [AddCommGroup X] [AddCommGroup Y] [AddCommGroup Z]
    (F : X →+ Y) (G : Y → X) (B : X →+ Z) (H : Z →+ Z) (value : Y → Z)
    (sectionEq : ∀ y, F (G y) = y)
    (fixed : ∀ x, F x = 0 → H (B x) = 0)
    (bright : ∀ y, H (B (G y)) = value y) (x : X) :
    H (B x) = value (F x) := by
  have h := fixed (x-G (F x)) (by rw [map_sub, sectionEq, sub_self])
  rw [map_sub, map_sub, bright] at h
  exact sub_eq_zero.mp h

section RingIdentities
variable {R : Type} [Ring R]

/-- Rectangular maps can be read as blocks of one endomorphism ring. -/
theorem forwardStep (U V E A : R) (h : U * V = 1) (T : R) :
    U*(U*E-E*A-T) =
    (U*E-E*A-T)*A - E*(1-A*A) + T*A +
    U*((U+V)*E-E*A-E*A) - U*T := by
  have p : U*(V*E) = E := by rw [← mul_assoc,h,one_mul]
  rw [add_mul, mul_sub U (U*E+V*E-E*A) (E*A), mul_sub U (U*E+V*E) (E*A), mul_add U, p]
  noncomm_ring

theorem backwardStep (U V E A : R) (h : V * U = 1) (T : R) :
    V*(U*E-E*A-T) =
    (U*E-E*A-T)*A + E*(1-A*A) + T*A -
    ((U+V)*E-E*A-E*A)*A - V*T := by
  rw [mul_sub, mul_sub, ← mul_assoc V U, h]
  noncomm_ring

end RingIdentities

theorem accumulate (e p q : ℝ) (a : ℕ → ℝ) (first : a 0 ≤ e)
    (step : ∀ n : ℕ, a (n+1) ≤ a n + p + (n:ℝ)*q) (k : ℕ) :
    a k ≤ e + (k:ℝ)*p + k*(k-1:ℝ)/2*q := by
  induction k with
  | zero => simpa using first
  | succ i ih =>
    push_cast
    linarith [step i]

end Frame405

#print axioms Frame405.echoSplit
#print axioms Frame405.sharedCost
#print axioms Frame405.incompatible
#print axioms Frame405.threeClocks
#print axioms Frame405.kernelFilter
#print axioms Frame405.forwardStep
#print axioms Frame405.backwardStep
#print axioms Frame405.accumulate
