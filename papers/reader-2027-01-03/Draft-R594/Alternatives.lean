import Mathlib

namespace Alternatives
open Finset

/- a and b are the two rescaled column norms for each correct outcome.
   t² bounds the sum of squared common-direction amplitudes.
   c is the dimension of the orthogonal complement. -/
theorem combine {ι : Type*} [Fintype ι] (a b r : ι → ℝ)
    (c t : ℝ) (hc : 0 < c) (ht : 0 ≤ t)
    (ha : ∑ i, (a i)^2 ≤ t^2)
    (hb : ∑ i, (b i)^2 ≤ c^2)
    (hr : ∀ i, r i ≤ (a i+b i)^2) :
    ∑ i, r i ≤ (t+c)^2 := by
  rcases ht.eq_or_lt with h|h
  · subst t
    simp at ha ⊢
    refine le_trans (Finset.sum_le_sum ?_) hb
    intro i hi
    have hj : (a i)^2 ≤ ∑ j, (a j)^2 := single_le_sum
      (f := fun j ↦ (a j)^2) (fun j _ ↦ sq_nonneg _) hi
    have hh : a i=0 := by nlinarith
    simpa [hh] using hr i
  have hp := mul_pos hc h
  apply le_of_mul_le_mul_left _ hp
  calc
    c*t * ∑ i, r i = ∑ i, c*t*r i := Finset.mul_sum .. 
    _ ≤ ∑ i, (t+c)*(c*(a i)^2+t*(b i)^2) := by
      apply Finset.sum_le_sum
      intro i _
      have w := mul_le_mul_of_nonneg_left (hr i) hp.le
      nlinarith [sq_nonneg (c*a i-t*b i)]
    _ = (t+c)*(c*(∑ i, (a i)^2)+t*(∑ i, (b i)^2)) := by
      simp only [Finset.mul_sum, Finset.sum_add_distrib, mul_add]
    _ ≤ (t+c)*(c*t^2+t*c^2) := by gcongr
    _ = c*t*(t+c)^2 := by ring

theorem sharp {m c t p : ℝ} (dim : c=m-1) (comp : p=1-t^2)
    (dimpos : 0 < m) :
    ((t+c)/m)^2+(m-1)*((t-1)/m)^2+p/m=1 := by
  rw [dim,comp]
  field_simp
  ring

theorem perfect (t c p : ℝ) (hc : 0 ≤ c) (ht : 0 ≤ t)
    (hp : t^2+p=1) (nonneg : 0 ≤ p)
    (score : (1+c)^2 ≤ (t+c)^2) : p=0 := by
  have bound : 1 ≤ t := by nlinarith
  nlinarith

theorem phases (p m u v : ℝ) (hp : p=(u+v)/2)
    (hu : u ≤ 1-m) (hv : v ≤ 1-m) : p ≤ 1-m := by linarith

end Alternatives
#print axioms Alternatives.combine
#print axioms Alternatives.sharp
#print axioms Alternatives.perfect
#print axioms Alternatives.phases
