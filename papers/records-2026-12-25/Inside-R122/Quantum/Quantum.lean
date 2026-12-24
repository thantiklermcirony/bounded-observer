import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/- R122. Selected scalar steps in the separated quantum reader.
   The Fock-space arguments are in README.md. -/
namespace Quantum

theorem transit (x a w n d t : ℝ)
    (ht : a+w+n*d ≤ x+t) (q : ℝ) (hq : q ≤ n) (hd : 0 ≤ d) :
    a+w ≤ x+t-q*d := by nlinarith

theorem mode_moment (p k : ℝ) (hp : p ≤ 0) (hk : 0 ≤ k) :
    (-p-k)^2 ≤ (p-k)^2 := by nlinarith

theorem binomial_step (x : ℝ) :
    ((x-1/2)^2+(x+1/2)^2)/2=x^2+1/4 := by ring

theorem centered_energy (x y : ℝ) :
    (x+y)^2 ≤ 2*(x^2+y^2) := by nlinarith [sq_nonneg (x-y)]

theorem propagation (x : ℝ) (hx : 0 ≤ x) (hy : x ≤ 1/4) :
    1/3 ≤ 1-(8/3)*x ∧ 1-(8/3)*x ≤ 1 := by constructor <;> linarith

theorem kernel_gap (a m r : ℝ) (ha : 0 ≤ a) (hm : m ≤ 1-a)
    (hr : 1-a/10 ≤ r) : 9*a/10*m ≤ r-m := by
  nlinarith [mul_nonneg ha (show 0 ≤ 1-m by linarith)]

theorem purity_cost (e : ℝ) (h : 0 ≤ e) (p : e ≤ 1) :
    (1+e)/2 ≤ 1 ∧ 0 ≤ (1+e)/2 := by constructor <;> linarith

theorem reverse_triangle (p q b : ℝ) (h : q+b ≥ p) (e : b ≤ p/2) :
    p/2 ≤ q := by linarith

theorem sample (a k r : ℝ)
    (ha : 0 ≤ a) (hb : a ≤ 384/1000000)
    (hk : 0 ≤ k) (hl : k ≤ 351/1000)
    (hr : 0 ≤ r) (hs : r ≤ 22/7) :
    100*(a*(4*k+r))^2 < 305/1000000 := by
  have ht := mul_le_mul hb (show 4*k+r ≤ 4*(351/1000)+22/7 by linarith)
      (by linarith) (by norm_num)
  have hu := mul_nonneg ha (show 0 ≤ 4*k+r by linarith)
  nlinarith only [ht, hu]
theorem one_bit (a b t e u v : ℝ)
    (ha : a ≤ t*u/2) (hb : b ≤ t*v/2) (h : 1-2*e ≤ a+b) :
    1-2*e ≤ t*((u+v)/2) := by linarith

theorem energy_cost (r t e w k n : ℝ)
    (hr : 0 ≤ r) (h : r ≤ t*e) (c : n*t^2 ≤ k*w^2)
    (hn : 0 ≤ n) : n*r^2 ≤ k*(w*e)^2 := by
  have hh : r^2 ≤ (t*e)^2 := by nlinarith
  calc
    n*r^2 ≤ n*(t*e)^2 := mul_le_mul_of_nonneg_left hh hn
    _ = n*t^2*e^2 := by ring
    _ ≤ k*w^2*e^2 := mul_le_mul_of_nonneg_right c (sq_nonneg e)
    _ = k*(w*e)^2 := by ring

#print axioms transit
#print axioms mode_moment
#print axioms binomial_step
#print axioms centered_energy
#print axioms propagation
#print axioms kernel_gap
#print axioms purity_cost
#print axioms reverse_triangle
#print axioms sample
#print axioms one_bit
#print axioms energy_cost
end Quantum
