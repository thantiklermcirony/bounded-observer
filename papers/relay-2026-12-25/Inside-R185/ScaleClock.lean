import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.GroupWithZero.Finset
import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Fintype.Basic
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

open Finset
namespace ScaleClock
set_option maxHeartbeats 3200000
set_option maxRecDepth 8000

/- Positivity on a triple selects one point on the unit circle. -/
theorem triple (x y : ℝ) (h : x^2 + y^2 = 1) (p : 0 ≤ 2*x-2) :
    x = 1 ∧ y = 0 := by
  have hx : x = 1 := by nlinarith [sq_nonneg y, sq_nonneg (x-1)]
  subst x
  constructor
  · rfl
  · nlinarith [sq_nonneg y]

theorem potentials {ι : Type} (d : ι → ι → ℝ) (r : ι)
    (h : ∀ i j k, d i j + d j k = d i k) (i j : ι) :
    d i j = d i r - d j r := by linarith [h i j r]

theorem localPhase (f g : Bool → ℝ) (p : Bool → Bool → ℝ) :
    (p true true + f true + g true) - (p true false + f true + g false)
      - (p false true + f false + g true) + (p false false + f false + g false) =
    p true true - p true false - p false true + p false false := by ring

theorem affineGap (a b z x y : ℝ) :
    (a*(z+x+y)+b) - (a*(z+x)+b) - (a*(z+y)+b) + (a*z+b) = 0 := by ring

theorem curvature (a b c h : ℝ) (u : b^2-a^2 = h) (v : c^2-b^2 = h) :
    (2*b-a-c)*(a+b)*(b+c)*(a+c) = 2*h^2 := by
  calc
    _ = ((b^2-a^2)*(b+c)-(c^2-b^2)*(a+b))*(a+c) := by ring
    _ = h*((b^2-a^2)+(c^2-b^2)) := by
      conv => lhs; rw [u,v]
      ring
    _ = 2*h^2 := by rw [u,v]; ring

theorem strictGap (a b c h : ℝ) (pa : 0 < a) (pb : 0 < b) (pc : 0 < c)
    (u : b^2-a^2 = h) (v : c^2-b^2 = h) (ne : h ≠ 0) :
    0 < 2*b-a-c := by
  by_contra! w
  have q := mul_nonpos_of_nonpos_of_nonneg
    (mul_nonpos_of_nonpos_of_nonneg
      (mul_nonpos_of_nonpos_of_nonneg w (add_pos pa pb).le)
      (add_pos pb pc).le) (add_pos pa pc).le
  rw [curvature a b c h u v] at q
  nlinarith [sq_pos_of_ne_zero ne]

theorem twoPowers (x y a b : ℝ) (ne : a ≠ b)
    (u : x+a*y = 0) (v : x+b*y = 0) : x = 0 ∧ y = 0 := by
  have h : (a-b)*y = 0 := by linarith
  have hy := (mul_eq_zero.mp h).resolve_left (sub_ne_zero.mpr ne)
  rw [hy] at u
  exact ⟨by simpa using u, hy⟩

theorem charges :
    (9^3+10^3 : ℕ) = 1^3+12^3 ∧ (9^3+10^3 : ℕ) = 1729 ∧
    (1+12^4 : ℤ)-(9^4+10^4) = 4176 ∧
    (1+12^5 : ℤ)-(9^5+10^5) = 89784 ∧
    (1+12^6 : ℤ)-(9^6+10^6) = 1454544 := by norm_num

theorem scaledGap (a : ℝ) :
    ((20737/4176-16561/4176)*a^2+(159049/29928-248833/29928)*a+
      (2985985/727272-1531441/727272)) = (a-1)*(a-2) := by ring

theorem between (a : ℝ) (l : 1 < a) (u : a < 2) : (a-1)*(a-2) < 0 :=
  mul_neg_of_pos_of_neg (by linarith) (by linarith)

theorem pulse (s r : ℝ) : s^2 + (2*s*r+r^2) = (s+r)^2 := by ring

theorem bloch (x z u v : ℝ) (l : x^2+z^2 ≤ 1) (r : u^2+v^2 ≤ 1) :
    x*v+z*u ≤ 1 := by nlinarith [sq_nonneg (x-v), sq_nonneg (z-u)]

theorem separable {ι : Type} (s : Finset ι) (w x z u v : ι → ℝ)
    (pos : ∀ i ∈ s, 0 ≤ w i) (norm : ∑ i ∈ s, w i = 1)
    (l : ∀ i ∈ s, x i ^ 2 + z i ^ 2 ≤ 1)
    (r : ∀ i ∈ s, u i ^ 2 + v i ^ 2 ≤ 1) :
    ∑ i ∈ s, w i * (1/2+(x i*v i+z i*u i)/4) ≤ 3/4 := by
  calc
    _ ≤ ∑ i ∈ s, w i * (3/4) := by
      apply sum_le_sum
      intro i hi
      apply mul_le_mul_of_nonneg_left _ (pos i hi)
      linarith [bloch _ _ _ _ (l i hi) (r i hi)]
    _ = _ := by rw [← sum_mul, norm]; ring

theorem oppositeSign (x y : ℝ) (u : 0.9604 < x) (v : y < -0.9604) :
    0.9802 < 1/2+(x-y)/4 := by linarith

theorem finiteError (p d : ℝ) (h : 0.9802 < p) (l : 0 ≤ d) (u : d < 0.00004) :
    0.98 < p-4*d ∧ 0.98 < p-2*(d+d^2) := by
  constructor
  · linarith
  · nlinarith [mul_nonneg l (sub_nonneg.mpr u.le)]


/- Plateau sensitivity. The four real arguments are bounds on integrals. -/
theorem phaseWindow (a b delta j : ℝ) (pos : 0 < delta)
    (avg : delta ≤ a) (stable : 0.95*a < b) (mass : 0.6*b ≤ j) :
    delta/2 < j := by linarith

theorem traceSquared (p : ℝ) (lo : 1/5 < p) (hi : p < 1/2) :
    0.28^2 < p*(1-p)/2 := by
  nlinarith [mul_pos (sub_pos.mpr lo) (show 0 < 4/5-p by linarith)]

/- Exact support test for all charges that could reach the smooth feature. -/
theorem support (n a : ℝ) (na : n ≤ 2) (lo : 3/4 ≤ a) :
    n < 5*a^3 := by
  have h : (3/4 : ℝ)^3 ≤ a^3 := pow_le_pow_left₀ (by norm_num) lo 3
  linarith

end ScaleClock

#print axioms ScaleClock.triple
#print axioms ScaleClock.potentials
#print axioms ScaleClock.localPhase
#print axioms ScaleClock.affineGap
#print axioms ScaleClock.curvature
#print axioms ScaleClock.strictGap
#print axioms ScaleClock.twoPowers
#print axioms ScaleClock.charges
#print axioms ScaleClock.scaledGap
#print axioms ScaleClock.between
#print axioms ScaleClock.pulse
#print axioms ScaleClock.bloch
#print axioms ScaleClock.separable
#print axioms ScaleClock.oppositeSign
#print axioms ScaleClock.finiteError
#print axioms ScaleClock.phaseWindow
#print axioms ScaleClock.traceSquared
#print axioms ScaleClock.support
