import Mathlib.Tactic.FieldSimp
import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Logic.Function.Iterate

namespace Record221

-- Transfer the kernel on a single state without evaluating a spectral gap.
theorem kernels {α : Type} [Zero α] (A B P Q : α → α) (x : α)
    (agree : A x = B x)
    (annA : ∀ y, P (A y) = 0) (annB : ∀ y, Q (B y) = 0)
    (fixA : ∀ y, A y = 0 → P y = y)
    (fixB : ∀ y, B y = 0 → Q y = y)
    (aq : ∀ y, A (Q y) = Q (A y))
    (bp : ∀ y, B (P y) = P (B y))
    (pq : ∀ y, P (Q y) = Q (P y)) : P x = Q x := by
  have hp : Q (P x) = P x := fixB _ (by rw [bp, ← agree, annA])
  have hq : P (Q x) = Q x := fixA _ (by rw [aq, agree, annB])
  exact hp.symm.trans ((pq x).symm.trans hq)

theorem dressed {α : Type} (U D : α → α) (inv : ∀ y, U (U y) = y)
    (x : α) (init : U x = x) (m : ℕ) :
    (U ∘ D ∘ U)^[m] x = U (D^[m] x) := by
  induction m with
  | zero => exact init.symm
  | succ n ih =>
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply', ih]
    simp only [Function.comp_apply, inv]

theorem antisym (a b c d : ℝ) :
    (a^2+b^2)*(c^2+d^2)-(a*c+b*d)^2=(a*d-b*c)^2 := by ring

theorem det3 :
    (1:ℝ)*(1/6*(1/120)-1/24*(1/24))
    -1/2*(1/2*(1/120)-1/6*(1/24))
    +1/6*(1/2*(1/24)-1/6*(1/6)) = -1/8640 := by norm_num

open Finset in
theorem degree (n : ℕ) :
    (∑ j ∈ range n, (4*j+2)) = 2*n^2 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, ih]
    ring

theorem weak_direction (n : ℕ) :
    2*(n+1)^2-2*n^2 = 4*n+2 := by
  rw [Nat.sub_eq_of_eq_add]
  ring

theorem ratio (x : ℝ) (hx : 0 < x) (h : 1 ≤ x) :
    x^2/((2*x)^2*(2*x-1)*(2*x+1))=1/(4*(4*x^2-1)) := by
  have h1 : 0 < 2*x-1 := by linarith
  have h2 : 0 < 4*x^2-1 := by nlinarith
  rw [div_eq_div_iff (by positivity) (by positivity)]
  ring

theorem two_colour (g r b : ℝ) :
    ((g^2*b/2-g^2*r/2)^2/8)=g^4*(r-b)^2/32 := by ring

theorem hidden_colour (g h r b : ℝ) :
    (g^2*h*b/6+g^2*h*r/4)-(g^2*h*r/6+g^2*h*b/4)=
    -g^2*h*(b-r)/12 := by ring

theorem error {a b c e : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c)
    (h : a+b+c ≤ e) : (a+b+c)^2 ≤ e^2 := by nlinarith

theorem product_loss {x y a b : ℝ} (hx : 0 ≤ x) (hy : 0 ≤ y)
    (h : 0 ≤ a) (k : 0 ≤ b)
    (h₁ : 1-x ≤ a) (h₂ : 1-y ≤ b) : 1-x*y ≤ a+b := by
  by_cases p : 1 ≤ x
  · nlinarith [mul_le_mul_of_nonneg_right p hy]
  by_cases q : 1 ≤ y
  · nlinarith [mul_le_mul_of_nonneg_left q hx]
  nlinarith [mul_nonneg (sub_nonneg.mpr (le_of_not_ge p))
    (sub_nonneg.mpr (le_of_not_ge q))]

end Record221

#print axioms Record221.kernels
#print axioms Record221.dressed
#print axioms Record221.antisym
#print axioms Record221.det3
#print axioms Record221.degree
#print axioms Record221.weak_direction
#print axioms Record221.ratio
#print axioms Record221.two_colour
#print axioms Record221.hidden_colour
#print axioms Record221.error
#print axioms Record221.product_loss
