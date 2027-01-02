import Mathlib

namespace ManySectors

theorem blockTotal (x : ℝ) :
    (6626 - 4*x) + (1220 + 9*x) + (6626 - 4*x) = 14472 + x := by
  ring

theorem carrierPair (x y : ℝ) :
    (14472+x) + (-14473+y) = (x - 1/2)+(y - 1/2) := by
  ring

theorem sectorRatio (k m : ℝ) :
    4*(m-k)*(k+1) = (m+1)^2 - (2*k+1-m)^2 := by
  ring

theorem singular (s a x y : ℝ) (hs : 0 ≤ s) (ha : 0 ≤ a) :
    a^2*(x-y)^2 ≤ 2*((s*x-a*y)^2 + (s*y-a*x)^2) := by
  have h := mul_nonneg (show 0 ≤ s*(s+2*a) by positivity) (sq_nonneg (x-y))
  have h' := sq_nonneg ((s-a)*(x+y))
  linarith

theorem transport {ι : Type*} [Fintype ι] (s x y : ι → ℝ) (a e : ℝ)
    (hs : ∀ i, 0 ≤ s i) (ha : 0 ≤ a)
    (h : ∑ i, (s i*x i - a*y i)^2 ≤ e)
    (h' : ∑ i, (s i*y i - a*x i)^2 ≤ e) :
    a^2 * ∑ i, (x i - y i)^2 ≤ 4*e := by
  have H := Finset.sum_le_sum (s := Finset.univ)
    (fun i _ => singular (s i) a (x i) (y i) (hs i) ha)
  rw [← Finset.mul_sum, ← Finset.mul_sum, Finset.sum_add_distrib] at H
  linarith

theorem population (q a b m : ℝ) (hq : q ≥ 0)
    (h : a ≤ q*b) (hb : b ≤ m) : a ≤ q*m := by
  exact le_trans h (mul_le_mul_of_nonneg_left hb hq)

end ManySectors

#print axioms ManySectors.blockTotal
#print axioms ManySectors.carrierPair
#print axioms ManySectors.sectorRatio
#print axioms ManySectors.singular
#print axioms ManySectors.transport
#print axioms ManySectors.population
