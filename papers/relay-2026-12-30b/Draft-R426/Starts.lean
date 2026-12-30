import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Starts426

open Finset

theorem rankSplit (q m D y j : ℝ) (hq : 0 ≤ q) (hy : D ≤ y)
    (hj : q*(m-D/2) < j) : q*y/2 < j-q*(m-y) := by
  nlinarith [mul_le_mul_of_nonneg_left hy hq]

theorem weightedEvent {ι : Type} (s : Finset ι) (w l a : ι → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (ha : ∀ i ∈ s, 0 ≤ a i)
    (hb : ∀ i ∈ s, a i ≤ 1) :
    (∑ i ∈ s, w i * l i * a i)^2 ≤
    (∑ i ∈ s, w i * (l i)^2) * (∑ i ∈ s, w i * a i) := by
  let L := ∑ i ∈ s, w i * l i * a i
  let M := ∑ i ∈ s, w i * a i
  let B := ∑ i ∈ s, w i * (l i)^2
  have hm : 0 ≤ M := sum_nonneg fun i hi => mul_nonneg (hw i hi) (ha i hi)
  change L^2 ≤ B * M
  rcases hm.eq_or_lt with h|h
  · have hz := (sum_eq_zero_iff_of_nonneg (s:=s)
        (f:=fun i => w i * a i) (fun i hi => mul_nonneg (hw i hi) (ha i hi))).mp h.symm
    have hl : L = 0 := by
      apply sum_eq_zero
      intro i hi
      rw [mul_right_comm, hz i hi, zero_mul]
    rw [hl, ← h]
    simp
  · have ht : 0 ≤ ∑ i ∈ s, (M^2 * (w i * (l i)^2) -
          (2*M*L) * (w i * l i * a i) + L^2 * (w i * a i)) := by
      apply sum_nonneg
      intro i hi
      have hk := mul_nonneg (mul_nonneg (hw i hi) (ha i hi)) (sq_nonneg (M*l i-L))
      have hr := mul_nonneg (mul_nonneg (hw i hi) (sub_nonneg.mpr (hb i hi)))
        (sq_nonneg (M*l i))
      linarith
    rw [sum_add_distrib, sum_sub_distrib, ← mul_sum, ← mul_sum, ← mul_sum] at ht
    change 0 ≤ M^2*B - 2*M*L*L + L^2*M at ht
    apply le_of_mul_le_mul_left _ h
    linarith

theorem purity {ι : Type} (s : Finset ι) (p : ι → ℝ)
    (h : ∀ i ∈ s, 0 ≤ p i) (ht : ∑ i ∈ s, p i = 1) :
    ∑ i ∈ s, (p i)^2 ≤ 1 := by
  calc
    _ ≤ ∑ i ∈ s, p i := by
      apply sum_le_sum
      intro i hi
      have hp : p i ≤ 1 := ht ▸ single_le_sum h hi
      nlinarith [h i hi]
    _ = 1 := ht

theorem spatialCost (W target tail bound actual : ℝ) (hw : 0 < W)
    (hl : tail ≤ target) (ha : target ≤ actual)
    (hc : (actual-tail)^2*W ≤ bound) :
    W*(target-tail)^2 ≤ bound := by
  have h := mul_le_mul_of_nonneg_left
    (pow_le_pow_left₀ (sub_nonneg.mpr hl) (sub_le_sub_right ha tail) 2) hw.le
  linarith

theorem contrast (a b lo hi : ℝ) (hlo : 0 ≤ lo) (hhi : hi ≤ 1)
    (hlo' : lo ≤ 1) (hhi' : 0 ≤ hi) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hs : 12/100 ≤ (1-a)*lo+a*hi-((1-b)*lo+b*hi)) :
    12/100 ≤ a ∨ 12/100 ≤ b := by
  rcases le_total lo hi with h|h
  · left
    nlinarith [mul_nonneg hb (sub_nonneg.mpr h), mul_le_mul_of_nonneg_left
      (show hi-lo ≤ 1 by linarith) ha]
  · right
    nlinarith [mul_nonneg ha (sub_nonneg.mpr h), mul_le_mul_of_nonneg_left
      (show lo-hi ≤ 1 by linarith) hb]

theorem lowRead (x : ℝ) (h : 28/100 ≤ x) : (61/100)*(1-x) < 44/100 := by
  linarith

theorem highRead (x : ℝ) (h : x ≤ 8/100) : 39/100+(61/100)*x < 44/100 := by
  linarith

theorem pairedLow (p x : ℝ) (hp : 37/100 ≤ p) (hx : 88/100 ≤ x) :
    31/50*(1-p*x) < 44/100 := by
  nlinarith

theorem pairedHigh (p x : ℝ) (hp : p ≤ 38/100) (hp0 : 0 ≤ p) (hx : x ≤ 20/100) :
    19/50+31/50*p*x < 44/100 := by
  nlinarith

end Starts426

#print axioms Starts426.rankSplit
#print axioms Starts426.weightedEvent
#print axioms Starts426.purity
#print axioms Starts426.spatialCost
#print axioms Starts426.contrast
#print axioms Starts426.lowRead
#print axioms Starts426.highRead
#print axioms Starts426.pairedLow
#print axioms Starts426.pairedHigh
