import Mathlib.Analysis.SpecialFunctions.Log.Basic

namespace Inside527.Exchange

open Finset
variable {I : Type} [Fintype I]

theorem contact (x y a : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (ok : 0 < x → 0 < y) (ha : 0 < a) :
    x*Real.log a + x - a*y ≤ x*Real.log (x/y) := by
  rcases hx.eq_or_lt with h|h
  · rw [← h]
    simpa using mul_nonneg ha.le hy
  · have py := ok h
    have h1 := Real.log_le_sub_one_of_pos (show 0 < a/(x/y) by positivity)
    rw [Real.log_div ha.ne' (by positivity)] at h1
    have h2 := mul_le_mul_of_nonneg_left h1 h.le
    rw [mul_sub, show x*(a/(x/y)-1) = a*y-x by field_simp] at h2
    linarith

theorem weighted (X Y W : I → ℝ) (a : ℝ)
    (hx : ∀ i, 0 ≤ X i) (hy : ∀ i, 0 ≤ Y i)
    (supp : ∀ i, 0 < X i → 0 < Y i) (hw : ∀ i, 0 ≤ W i)
    (ha : 0 < a)
    (mass : ∑ i, W i*X i = a*∑ i, W i*Y i) :
    (∑ i, W i*X i)*Real.log a ≤ ∑ i, W i*(X i*Real.log (X i/Y i)) := by
  calc
    _ = ∑ i, (W i*X i*Real.log a + W i*X i - a*(W i*Y i)) := by
      rw [sum_sub_distrib,sum_add_distrib,← sum_mul,← mul_sum,← mass]
      ring
    _ ≤ _ := by
      apply sum_le_sum
      intro i _
      linarith only [mul_le_mul_of_nonneg_left (contact _ _ _ (hx i) (hy i) (supp i) ha) (hw i)]

theorem observation (X Y W : I → ℝ) (p q : ℝ)
    (hx : ∀ i, 0 ≤ X i) (hy : ∀ i, 0 ≤ Y i)
    (supp : ∀ i, 0 < X i → 0 < Y i)
    (lo : ∀ i, 0 ≤ W i) (hi : ∀ i, W i ≤ 1)
    (mx : ∑ i, X i = 1) (my : ∑ i, Y i = 1)
    (xp : ∑ i, W i*X i = p) (yq : ∑ i, W i*Y i = q)
    (p0 : 0 < p) (p1 : p < 1) (q0 : 0 < q) (q1 : q < 1) :
    p*Real.log (p/q)+(1-p)*Real.log ((1-p)/(1-q)) ≤
      ∑ i, X i*Real.log (X i/Y i) := by
  have hq := sub_pos.mpr q1
  have hp := sub_pos.mpr p1
  have h1 := weighted X Y W (p/q) hx hy supp lo (by positivity)
    (by rw [xp,yq,div_mul_cancel₀ _ q0.ne'])
  have a : ∑ i, (1-W i)*X i = 1-p := by simp_rw [sub_mul,one_mul,sum_sub_distrib,mx,xp]
  have b : ∑ i, (1-W i)*Y i = 1-q := by simp_rw [sub_mul,one_mul,sum_sub_distrib,my,yq]
  have h2 := weighted X Y (fun i => 1-W i) ((1-p)/(1-q)) hx hy supp
    (fun i => sub_nonneg.mpr (hi i)) (by positivity)
    (by rw [a,b,div_mul_cancel₀ _ hq.ne'])
  rw [xp] at h1
  rw [a] at h2
  refine le_trans (add_le_add h1 h2) ?_
  rw [← sum_add_distrib]
  apply le_of_eq
  exact sum_congr rfl fun i _ => by ring

theorem randomized (p q : ℝ) :
    p/2 + (1-q)/2 = (1+(p-q))/2 := by
  ring

end Inside527.Exchange

#print axioms Inside527.Exchange.contact
#print axioms Inside527.Exchange.weighted
#print axioms Inside527.Exchange.observation
#print axioms Inside527.Exchange.randomized
