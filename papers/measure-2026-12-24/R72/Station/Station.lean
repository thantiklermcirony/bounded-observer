import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Basic.Real.Basic

namespace LocalStation

-- Residual inequalities for numerical propagation.
def cost (K : ℝ) : ℕ → ℝ
  | 0 => 0
  | n+1 => K * cost K n + 1

theorem forward (d : ℕ → ℝ) (K e : ℝ) (hK : 0 ≤ K)
    (start : d 0 ≤ 0) (localStep : ∀ i, d (i+1) ≤ K*d i + e) (n : ℕ) :
    d n ≤ e * cost K n := by
  induction n with
  | zero => simpa [cost] using start
  | succ n ih =>
    rw [cost]
    nlinarith [localStep n, mul_le_mul_of_nonneg_left ih hK]

theorem geometric (K : ℝ) (n : ℕ) :
    (K-1) * cost K n = K^n - 1 := by
  induction n with
  | zero => simp [cost]
  | succ n ih =>
    rw [cost, pow_succ]
    linear_combination K*ih

set_option maxRecDepth 6000 in
theorem residualScale (e : ℝ) (h : e ≤ 2 * 10^32 / 16^128) :
    e * cost (10^6) 17 < 1/10^20 := by
  have a := geometric ((10:ℝ)^6) 17
  let C := cost ((10:ℝ)^6) 17
  have lem : ∀ x : ℝ, ((10:ℝ)^6-1)*x = ((10:ℝ)^6)^17 - 1 →
      e*x < 1/10^20 := by
    intro x hx
    have hp : 0 ≤ x := by linarith only [hx]
    have hu : x < 10^97 := by linarith only [hx]
    have r := mul_le_mul_of_nonneg_right h hp
    have t := mul_lt_mul_of_pos_left hu (show (0:ℝ) < 2 * 10^32 / 16^128 by norm_num)
    exact lt_trans (lt_of_le_of_lt r t) (by norm_num)
  exact lem C a

theorem momentTransfer (d e : ℝ) (h : d ≤ 33*e) (h0 : e ≤ 1/10^16) :
    10^6 * (27/100) * d < 1/10^9 := by linarith

theorem oppositeFlux (s a y : ℝ) : s*a*(-y) + s*a*y = 0 := by ring

theorem unaffected (u v r : ℝ) :
    (u+r*v/2)+r*(v+r*0^2)/2 = u+r*v := by ring

theorem anchor (D p q x : ℝ) (a : D = p) (b : D = q) (f : ℝ → ℝ) :
    f p + x = f q + x := by rw [← a, ← b]

theorem scalarCollision {X Y : Type*} (f : X → ℝ) (g : X → Y)
    (x y : X) (a : f x = f y) (b : g x ≠ g y) :
    ¬∃ decode : ℝ → Y, ∀ z, decode (f z) = g z := by
  rintro ⟨d, hd⟩
  apply b
  rw [← hd x, ← hd y, a]

theorem randomCollision (p q : ℝ) (norm : p+q ≤ 1) :
    1-p ≥ 1/2 ∨ 1-q ≥ 1/2 := by
  by_cases h : p ≤ 1/2
  · left; linarith
  · right; linarith

theorem branchScale (V lam H ps : ℝ) (hV : V ≠ 0) (hl : lam ≠ 0)
    (con : -(-V*lam)*ps/V+(-V*lam)^2/(4*V)+H = 0) :
    -ps = lam*V/4+H/lam := by
  field_simp at con ⊢
  nlinarith

theorem linkMismatch (s c : ℝ) (hs : s ≠ 0) (hc : c < 1) :
    0 < s*s*(1-c) := by
  exact mul_pos (by nlinarith [sq_pos_of_ne_zero hs]) (sub_pos.mpr hc)

theorem clockBound (z e : ℝ) (hz : z^2 ≤ 2) (he : 0 ≤ e) :
    z^2 * e ≤ 2*e := by
  exact mul_le_mul_of_nonneg_right hz he

end LocalStation

#print axioms LocalStation.forward
#print axioms LocalStation.geometric
#print axioms LocalStation.residualScale
#print axioms LocalStation.momentTransfer
#print axioms LocalStation.oppositeFlux
#print axioms LocalStation.unaffected
#print axioms LocalStation.anchor
#print axioms LocalStation.scalarCollision
#print axioms LocalStation.randomCollision
#print axioms LocalStation.branchScale
#print axioms LocalStation.linkMismatch
#print axioms LocalStation.clockBound
