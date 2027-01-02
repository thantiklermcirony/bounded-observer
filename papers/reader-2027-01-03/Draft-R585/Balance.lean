import Mathlib

namespace Balance
open Finset

theorem mono (f : ℝ → ℝ) (hf : StrictMono f) (x y : ℝ) :
    0 ≤ (x-y)*(f x-f y) := by
  rcases le_total y x with h|h
  · exact mul_nonneg (sub_nonneg.mpr h) (sub_nonneg.mpr (hf.monotone h))
  · exact mul_nonneg_of_nonpos_of_nonpos (sub_nonpos.mpr h) (sub_nonpos.mpr (hf.monotone h))

theorem spectrum {ι : Type*} (s : Finset ι) (w x y : ι → ℝ)
    (f : ℝ → ℝ) (hf : StrictMono f) (hw : ∀ j ∈ s, 0 ≤ w j)
    (cancel : ∑ j ∈ s, w j * ((x j-y j)*(f (x j)-f (y j))) = 0)
    (i : ι) (hi : i ∈ s) (hp : 0 < w i) : x i = y i := by
  have h := single_le_sum (f := fun j => w j * ((x j-y j)*(f (x j)-f (y j))))
    (fun j hj => mul_nonneg (hw j hj) (mono f hf _ _)) hi
  rw [cancel] at h
  have e := le_antisymm (nonpos_of_mul_nonpos_right h hp) (mono f hf _ _)
  rcases mul_eq_zero.mp e with g|g
  · exact sub_eq_zero.mp g
  · exact hf.injective (sub_eq_zero.mp g)

theorem ratio (p q r : ℝ) (hp : 0 < p) (hq : 0 < q)
    (hr : r*p=q) : (q-p)/(q+p) = (r-1)/(r+1) := by
  have h : 0 < r := pos_of_mul_pos_left (hr.symm ▸ hq : 0 < r*p) hp.le
  rw [← hr]
  field_simp

theorem stability (c x z e d : ℝ) (hc : 0 < c) (hx : 0 ≤ x)
    (lower : c*x^2 ≤ z) (upper : z ≤ d*e*x) : x = 0 ∨ x ≤ d*e/c := by
  by_cases h : x = 0
  · exact Or.inl h
  right
  rw [le_div_iff₀ hc]
  apply le_of_mul_le_mul_right _ (lt_of_le_of_ne hx (Ne.symm h))
  nlinarith

theorem slope (x tail c z : ℝ) (hc : 0 < c)
    (h : 2*tail ≤ x) (hl : c*(x-tail) ≤ z) : c*x ≤ 2*z := by
  linarith [mul_le_mul_of_nonneg_left h hc.le]

theorem clock (v a b c : ℝ) (hv : v ≠ 0)
    (h : a*v=c) (k : b*v=c) : a=b :=
  mul_right_cancel₀ hv (h.trans k.symm)

end Balance
#print axioms Balance.mono
#print axioms Balance.spectrum
#print axioms Balance.ratio
#print axioms Balance.stability
#print axioms Balance.slope
#print axioms Balance.clock
