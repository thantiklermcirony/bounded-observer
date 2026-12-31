import Mathlib.Analysis.SpecialFunctions.Log.Basic

namespace Inside532.Audit
open Finset

theorem split (p a q g u v r t : ℝ)
    (hu : u^2 = p*q) (hv : v^2 = (1-p)*(a-q))
    (hr : r^2 = p*(a-q)) (ht : t^2 = (1-p)*q)
    (cross : u*v = r*t) (bound : g ≤ (u+v)^2) :
    (r-t)^2 ≤ a-g := by
  nlinarith

theorem single (p a q g r t z : ℝ) (hz : 0 < z) (q0 : 0 ≤ p*q)
    (hr : r^2 = p*(a-q)) (ht : t^2 = (1-p)*q)
    (cost : (r-t)^2 ≤ a-g) :
    z*(p*a) ≤ (z+z^2)*q+(1+z)*(a-g) := by
  have hi : p*a = q + r^2 - t^2 := by nlinarith
  rw [hi]
  nlinarith [mul_le_mul_of_nonneg_left cost (show 0 ≤ 1+z by linarith),
    mul_nonneg (sq_nonneg z) q0, sq_nonneg ((r-t)-z*t)]

variable {I : Type} [Fintype I]

theorem total (p a q g r t : I → ℝ) (z : ℝ) (hz : 0 < z)
    (hq : ∀ i, 0 ≤ p i*q i)
    (hr : ∀ i, (r i)^2 = p i*(a i-q i)) (ht : ∀ i, (t i)^2 = (1-p i)*q i)
    (cost : ∀ i, (r i-t i)^2 ≤ a i-g i) (norm : ∑ i, a i = 1) :
    z*(∑ i, p i*a i) ≤ (z+z^2)*(∑ i, q i)+(1+z)*(1-∑ i, g i) := by
  have h := sum_le_sum (s := (univ : Finset I))
    (fun i _ => single (p i) (a i) (q i) (g i) (r i) (t i) z hz (hq i) (hr i) (ht i) (cost i))
  rw [sum_add_distrib,← mul_sum,← mul_sum,← mul_sum,sum_sub_distrib,norm] at h
  exact h

theorem optimized (x q t b c : ℝ) (hb : 0 < b) (hc : 0 < c)
    (hq : b^2 = q) (ht : c^2 = t)
    (all : ∀ z : ℝ, 0 < z → z*x ≤ (z+z^2)*q+(1+z)*t) :
    x ≤ (b+c)^2 := by
  have h := all (c/b) (by positivity)
  rw [← hq, ← ht] at h
  field_simp at h
  apply le_of_mul_le_mul_left _ hc
  nlinarith

theorem spectral (u p : ℝ) (hp : 0 ≤ p) (ub : p ≤ 1) :
    2*u*(1-u)*p ≤ 2*(p*u)*(1-p*u) := by
  nlinarith [mul_nonneg (sq_nonneg u) (mul_nonneg hp (sub_nonneg.mpr ub))]

end Inside532.Audit

#print axioms Inside532.Audit.split
#print axioms Inside532.Audit.single
#print axioms Inside532.Audit.total
#print axioms Inside532.Audit.optimized
#print axioms Inside532.Audit.spectral
