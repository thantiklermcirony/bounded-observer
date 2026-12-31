import Mathlib.Analysis.SpecialFunctions.Log.Basic

namespace Inside529.Common

open Finset

theorem thin (a b p : ℝ) (ha : 0 ≤ a) (h : a ≤ p) (hb : b ≤ p) :
    0 ≤ min a (max b 0) ∧ min a (max b 0) ≤ a ∧
    min a (max b 0)^2 ≤ b^2 ∧ a+b-p ≤ min a (max b 0) := by
  have h0 := le_min ha (le_max_right b 0)
  refine ⟨h0,min_le_left _ _,?_,le_min (by linarith) ((show a+b-p ≤ b by linarith).trans
    (le_max_left _ _))⟩
  have h1 : min a (max b 0) ≤ |b| :=
    (min_le_right _ _).trans (max_le (le_abs_self b) (abs_nonneg _))
  exact (pow_le_pow_left₀ h0 h1 2).trans_eq (sq_abs b)

variable {I : Type} [Fintype I]

theorem overlap (a b p : I → ℝ) (L : ℝ) (ha : ∀ i, 0 ≤ a i)
    (hp : ∀ i, a i ≤ p i) (hb : ∀ i, b i ≤ p i) (one : ∑ i, p i=1)
    (joint : L ≤ ∑ i, a i) :
    L+(∑ i, b i)-1 ≤ ∑ i, min (a i) (max (b i) 0) := by
  have h : ∑ i, (a i+b i-p i) ≤ ∑ i, min (a i) (max (b i) 0) :=
    sum_le_sum (fun i _ => (thin _ _ _ (ha i) (hp i) (hb i)).2.2.2)
  rw [sum_sub_distrib,sum_add_distrib,one] at h
  linarith

theorem energy (a b p : I → ℝ) (ha : ∀ i, 0 ≤ a i)
    (hp : ∀ i, a i ≤ p i) (hb : ∀ i, b i ≤ p i) :
    (∑ i, (min (a i) (max (b i) 0))^2) ≤ ∑ i, (b i)^2 :=
  sum_le_sum (fun i _ => (thin _ _ _ (ha i) (hp i) (hb i)).2.2.1)

theorem count (w u v : I → ℝ) (Q d : ℝ)
    (hu : ∑ i, u i^2 ≤ d) (hv : ∑ i, v i^2 ≤ 1)
    (hw : ∑ i, w i^2 ≤ Q) (nn : ∀ i, 0 ≤ w i) (pos : ∀ i, 0 ≤ u i*v i)
    (dom : ∀ i, w i ≤ (u i*v i)^2) :
    (∑ i, w i)^3 ≤ d*Q := by
  let r := fun i => Real.sqrt (w i)
  have hr (i : I) : r i^2=w i := Real.sq_sqrt (nn i)
  have hr0 (i : I) : 0 ≤ r i := Real.sqrt_nonneg _
  have cmp : ∑ i, r i ≤ ∑ i, u i*v i := by
    apply sum_le_sum
    intro i _
    exact (Real.sqrt_le_iff.mpr ⟨pos i,dom i⟩)
  have hl : (∑ i, r i)^2 ≤ d := calc
    _ ≤ (∑ i, u i*v i)^2 := pow_le_pow_left₀ (sum_nonneg (fun i _ => hr0 i)) cmp 2
    _ ≤ _ := by
      have hx := sum_mul_sq_le_sq_mul_sq (univ : Finset I) u v
      exact hx.trans ((mul_le_of_le_one_right (sum_nonneg (fun _ _ => sq_nonneg _)) hv).trans hu)
  have hrw : ∑ i, w i = ∑ i, Real.sqrt (r i)*(Real.sqrt (r i)*r i) := by
    apply sum_congr rfl
    intro i _
    rw [← mul_assoc,← sq,Real.sq_sqrt (hr0 i),← sq, hr]
  have hc := sum_mul_sq_le_sq_mul_sq (univ : Finset I)
    (fun i => Real.sqrt (r i)) (fun i => Real.sqrt (r i)*r i)
  rw [← hrw] at hc
  simp_rw [mul_pow,Real.sq_sqrt (hr0 _),hr] at hc
  have hj := sum_mul_sq_le_sq_mul_sq (univ : Finset I) r w
  simp_rw [hr] at hj
  have hw0 : 0 ≤ ∑ i, w i := sum_nonneg (fun i _ => nn i)
  have hQ : 0 ≤ Q := le_trans (sum_nonneg (fun _ _ => sq_nonneg _)) hw
  have hd : 0 ≤ d := (sq_nonneg _).trans hl
  rcases hw0.eq_or_lt with h0|h0
  · rw [← h0,zero_pow (by decide : 3 ≠ 0)]
    exact mul_nonneg hd hQ
  have h4 := pow_le_pow_left₀ (sq_nonneg _) hc 2
  rw [mul_pow] at h4
  have hl2 := hj.trans (mul_le_mul_of_nonneg_left hw hw0)
  have result := h4.trans (mul_le_mul hl hl2 (sq_nonneg _) hd)
  apply le_of_mul_le_mul_left _ h0
  linarith only [result]

end Inside529.Common

#print axioms Inside529.Common.thin
#print axioms Inside529.Common.overlap
#print axioms Inside529.Common.energy
#print axioms Inside529.Common.count
