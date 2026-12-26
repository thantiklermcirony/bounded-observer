import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace Opening

-- Unit of rest energy is the emitted mass. M is the incoming mass in those units.
-- A and B are squared speeds. R = B/A and D = A-B.
theorem ratio {M A B R D z p u v : ℝ} (relation : A*R = B) (diff : D = A-B)
    (fast : u^2 = M^2+A*(R*z*p)^2) (slow : v^2 = 1+B*p^2) (rel : u = z*v) :
    z^2*(1+R*D*p^2) = M^2 := by
  rw [rel] at fast
  rw [diff]
  linear_combination fast - z^2 * slow + (1+R)*z^2*p^2 * relation

theorem margin {M A B R D z p u v e : ℝ} (relation : A*R = B) (diff : D = A-B)
    (fast : u^2 = M^2+A*(R*z*p)^2) (slow : v^2 = 1+B*p^2) (rel : u = z*v)
    (line : e^2 = M^2+A*(R*z*p+2*p)^2) :
    (u+2*v)^2-e^2 = 4*(1+z-D*p^2) := by
  rw [diff]
  linear_combination fast + 4*(1+z)*slow + 4*v*rel - line - 4*z*p^2 * relation

theorem general {M R D t h : ℝ} (eq : t^2*(1+R*(1+t)) = M^2)
    (atRoot : D*h^2 = 1+t) : t^2*(1+R*D*h^2) = M^2 := by
  linear_combination eq + R*t^2*atRoot

theorem root {R D t h : ℝ} (eq : R*t^2+t = 1) (atRoot : D*h^2 = 1+t) :
    t^2*(1+R*D*h^2) = 1 := by
  linear_combination R*t^2 * atRoot + (1+t) * eq

theorem monotone {M r p h z t : ℝ} (hr : 0 ≤ r) (hp : 0 ≤ p) (ph : p ≤ h)
    (hz : 0 ≤ z) (ht : 0 ≤ t) (l : z^2*(1+r*p^2) = M^2)
    (k : t^2*(1+r*h^2) = M^2) :
    t ≤ z ∧ z*p ≤ t*h := by
  have a : p^2 ≤ h^2 := pow_le_pow_left₀ hp ph 2
  have b : 0 < 1+r*p^2 := by nlinarith [mul_nonneg hr (sq_nonneg p)]
  have c : 0 < 1+r*h^2 := by nlinarith [mul_nonneg hr (sq_nonneg h)]
  constructor
  · have d : t^2*(1+r*p^2) ≤ z^2*(1+r*p^2) := by
      refine le_trans ?_ (k.trans l.symm).le
      exact mul_le_mul_of_nonneg_left
        (add_le_add_right (mul_le_mul_of_nonneg_left a hr) _) (sq_nonneg _)
    nlinarith [le_of_mul_le_mul_right d b]
  · have m : (z*p)^2 * ((1+r*p^2)*(1+r*h^2)) ≤
        (t*h)^2 * ((1+r*p^2)*(1+r*h^2)) := by
      linear_combination M^2 * a + p^2*(1+r*h^2)*l - h^2*(1+r*p^2)*k
    nlinarith [le_of_mul_le_mul_right m (mul_pos b c),mul_nonneg ht (hp.trans ph)]

theorem earlier {D p h z t : ℝ} (hd : 0 < D) (hp : 0 ≤ p)
    (ph : p < h) (tz : t ≤ z) (atRoot : D*h^2 = 1+t) :
    0 < 1+z-D*p^2 := by
  have s : p^2 < h^2 := by nlinarith
  linarith [mul_lt_mul_of_pos_left s hd]

theorem later {D p h z t : ℝ} (hd : 0 < D) (hh : 0 ≤ h)
    (ph : h < p) (tz : z ≤ t) (atRoot : D*h^2 = 1+t) :
    1+z-D*p^2 < 0 := by
  have s : h^2 < p^2 := by nlinarith
  linarith [mul_lt_mul_of_pos_left s hd]

end Opening

#print axioms Opening.ratio
#print axioms Opening.margin
#print axioms Opening.general
#print axioms Opening.root
#print axioms Opening.monotone
#print axioms Opening.earlier
#print axioms Opening.later
