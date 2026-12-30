import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Deficit435

open Finset Real

theorem tangent (x y : ℝ) (hx : 0 < x) (hy : 0 < y) :
    y * (log x - log y) ≤ x - y := by
  rw [← Real.log_div hx.ne' hy.ne']
  refine le_trans (mul_le_mul_of_nonneg_left
    (Real.log_le_sub_one_of_pos (div_pos hx hy)) hy.le) ?_
  rw [mul_sub, mul_one, mul_div_cancel₀ _ hy.ne']

theorem logMix (x u : ℝ) (hx : 0 < x) (hu : 0 ≤ u) (hu' : u ≤ 1) :
    u * log x ≤ log (1 + u*(x-1)) := by
  have hy : 0 < 1 + u*(x-1) := by
    rcases hu.eq_or_lt with h | h
    · rw [← h]
      simp
    · linarith only [hu', mul_pos h hx]
  have h := tangent 1 _ zero_lt_one hy
  rw [Real.log_one] at h
  apply le_of_mul_le_mul_left _ hy
  linarith only [mul_le_mul_of_nonneg_left (tangent x _ hx hy) hu,
    mul_le_mul_of_nonneg_left h (sub_nonneg.mpr hu')]

theorem logPair (a u v : ℝ) (ha : 0 ≤ a) (ha' : a < 1)
    (hu : 0 ≤ u) (hu' : u ≤ 1) (hv : 0 ≤ v) (hv' : v ≤ 1) :
    u * log (1+a) + v * log (1-a) ≤ log (1+a*(u-v)) := by
  have h₁ := logMix (1+a) u (by linarith) hu hu'
  have h₂ := logMix (1-a) v (by linarith) hv hv'
  rw [show 1+u*(1+a-1) = 1+a*u by ring] at h₁
  rw [show 1+v*(1-a-1) = 1-a*v by ring] at h₂
  have hx : 0 < 1+a*u := by linarith only [mul_nonneg ha hu]
  have hy : 0 < 1-a*v := by linarith only [ha', mul_le_mul_of_nonneg_left hv' ha]
  refine le_trans (add_le_add h₁ h₂) ?_
  rw [← Real.log_mul hx.ne' hy.ne']
  apply Real.log_le_log (mul_pos hx hy)
  linarith only [mul_nonneg (sq_nonneg a) (mul_nonneg hu hv)]

theorem entropyTangent (d z : ℝ) (hd : 0 ≤ d) (hz : 0 < z) :
    d * log z + d - z ≤ d * log d := by
  rcases hd.eq_or_lt with h | h
  · rw [← h]
    simpa using hz.le
  · linarith only [tangent z d hz h]

-- An endpoint tilt is admissible when the second weighted probability vanishes.
theorem scalar (d a u v : ℝ) (hd : 0 ≤ d) (ha : 0 ≤ a) (ha' : a ≤ 1)
    (hu : 0 ≤ u) (hu' : u ≤ 1) (hv : 0 ≤ v) (hv' : v ≤ 1)
    (endPoint : a = 1 → d*v = 0) :
    d*(u*log (1+a) + v*log (1-a)) + d - (1+a*(u-v)) ≤ d * log d := by
  have hz : 1-a ≤ 1+a*(u-v) := by
    linarith only [mul_nonneg ha hu, mul_le_mul_of_nonneg_left hv' ha]
  rcases ha'.eq_or_lt with h | h
  · rcases mul_eq_zero.mp (endPoint h) with hd0 | hv0
    · rw [hd0]
      linarith only [hz, ha']
    · rw [h, hv0]
      have h₁ := logMix (1+1) u (by linarith) hu hu'
      rw [show 1+u*(1+1-1) = 1+1*(u-0) by ring] at h₁
      linarith only [entropyTangent d (1+1*(u-0)) hd (by linarith),
        mul_le_mul_of_nonneg_left h₁ hd]
  · linarith only [entropyTangent d (1+a*(u-v)) hd (by linarith),
      mul_le_mul_of_nonneg_left (logPair a u v ha h hu hu' hv hv') hd]

variable {ι : Type*} (t : Finset ι) (r u v : ι → ℝ)

theorem weighted (a p q : ℝ)
    (hr : ∀ i ∈ t, 0 ≤ r i) (total : ∑ i ∈ t, r i = 1)
    (hu : ∀ i ∈ t, u i ∈ Set.Icc (0 : ℝ) 1)
    (hv : ∀ i ∈ t, v i ∈ Set.Icc (0 : ℝ) 1)
    (balance : ∑ i ∈ t, u i = ∑ i ∈ t, v i)
    (hp : ∑ i ∈ t, r i * u i = p) (hq : ∑ i ∈ t, r i * v i = q)
    (ha : 0 ≤ a) (ha' : a ≤ 1) (endPoint : a = 1 → q = 0) :
    p * log (1+a) + q * log (1-a) ≤
      ∑ i ∈ t, r i * log ((t.card : ℝ) * r i) := by
  have hne : t.Nonempty := by
    by_contra h
    rw [Finset.not_nonempty_iff_eq_empty.mp h, sum_empty] at total
    exact zero_ne_one total
  have hD : 0 < (t.card : ℝ) := Nat.cast_pos.mpr (card_pos.mpr hne)
  have hend (i : ι) (hi : i ∈ t) (h : a = 1) : (t.card : ℝ)*r i * v i = 0 := by
    have hz := (sum_eq_zero_iff_of_nonneg
      (fun j hj => mul_nonneg (hr j hj) (hv j hj).1)).mp (hq.trans (endPoint h))
    rw [mul_assoc, hz i hi, mul_zero]
  have bound :
      (∑ i ∈ t, (((t.card : ℝ)*(r i*u i))*log (1+a) +
         ((t.card : ℝ)*(r i*v i))*log (1-a) +
         (t.card : ℝ)*r i - (1 + a*(u i-v i)))) ≤
        ∑ i ∈ t, (t.card : ℝ) * (r i * log ((t.card : ℝ)*r i)) := by
    refine sum_le_sum ?_
    intro i hi
    linarith only [scalar _ a (u i) (v i) (mul_nonneg hD.le (hr i hi)) ha ha'
      (hu i hi).1 (hu i hi).2 (hv i hi).1 (hv i hi).2 (hend i hi)]
  simp only [sum_sub_distrib, sum_add_distrib, ← sum_mul, ← mul_sum, total,
    hp, hq, balance, sum_const, nsmul_eq_mul] at bound
  apply le_of_mul_le_mul_left _ hD
  linarith only [bound]

theorem normalized (hr : ∀ i ∈ t, 0 ≤ r i) (total : ∑ i ∈ t, r i = 1) :
    (∑ i ∈ t, r i * log ((t.card : ℝ) * r i)) =
      log (t.card : ℝ) + ∑ i ∈ t, r i * log (r i) := by
  have hne : t.Nonempty := by
    by_contra h
    rw [Finset.not_nonempty_iff_eq_empty.mp h, sum_empty] at total
    exact zero_ne_one total
  have hD : 0 < (t.card : ℝ) := Nat.cast_pos.mpr (card_pos.mpr hne)
  calc
    _ = ∑ i ∈ t, (r i * log (t.card : ℝ) + r i * log (r i)) := by
      refine sum_congr rfl ?_
      intro i hi
      rcases (hr i hi).eq_or_lt with hz | hz
      · rw [← hz]
        simp
      · rw [Real.log_mul hD.ne' hz.ne', mul_add]
    _ = _ := by rw [sum_add_distrib, ← sum_mul, total, one_mul]

theorem sharpOrdered (p q : ℝ)
    (hr : ∀ i ∈ t, 0 ≤ r i) (total : ∑ i ∈ t, r i = 1)
    (hu : ∀ i ∈ t, u i ∈ Set.Icc (0 : ℝ) 1)
    (hv : ∀ i ∈ t, v i ∈ Set.Icc (0 : ℝ) 1)
    (balance : ∑ i ∈ t, u i = ∑ i ∈ t, v i)
    (hp : ∑ i ∈ t, r i * u i = p) (hq : ∑ i ∈ t, r i * v i = q)
    (order : q ≤ p) :
    p * log (2*p/(p+q)) + q * log (2*q/(p+q)) ≤
      log (t.card : ℝ) + ∑ i ∈ t, r i * log (r i) := by
  rw [← normalized t r hr total]
  have hq0 : 0 ≤ q := hq ▸ sum_nonneg fun i hi => mul_nonneg (hr i hi) (hv i hi).1
  rcases (add_nonneg (le_trans hq0 order) hq0).eq_or_lt with h | h
  · have ht := weighted t r u v 0 p q hr total hu hv balance hp hq
      le_rfl zero_le_one (fun e => (zero_ne_one e).elim)
    have h₁ : p = 0 := by linarith
    have h₂ : q = 0 := by linarith
    simpa [h₁, h₂] using ht
  · have hlo : 0 ≤ (p-q)/(p+q) := div_nonneg (sub_nonneg.mpr order) h.le
    have hhi : (p-q)/(p+q) ≤ 1 := (div_le_one h).mpr (by linarith)
    have he : (p-q)/(p+q) = 1 → q = 0 := by
      intro h₁
      linarith only [(div_eq_one_iff_eq h.ne').mp h₁]
    have ht := weighted t r u v _ p q hr total hu hv balance hp hq hlo hhi he
    rw [show 1+(p-q)/(p+q) = 2*p/(p+q) by field_simp; ring,
        show 1-(p-q)/(p+q) = 2*q/(p+q) by field_simp; ring] at ht
    exact ht

noncomputable def pairCost (p q : ℝ) : ℝ :=
  p * log (2*p/(p+q)) + q * log (2*q/(p+q))

theorem sharp (p q : ℝ)
    (hr : ∀ i ∈ t, 0 ≤ r i) (total : ∑ i ∈ t, r i = 1)
    (hu : ∀ i ∈ t, u i ∈ Set.Icc (0 : ℝ) 1)
    (hv : ∀ i ∈ t, v i ∈ Set.Icc (0 : ℝ) 1)
    (balance : ∑ i ∈ t, u i = ∑ i ∈ t, v i)
    (hp : ∑ i ∈ t, r i * u i = p) (hq : ∑ i ∈ t, r i * v i = q) :
    pairCost p q ≤ log (t.card : ℝ) + ∑ i ∈ t, r i * log (r i) := by
  rcases le_total q p with order | order
  · exact sharpOrdered t r u v p q hr total hu hv balance hp hq order
  · have h := sharpOrdered t r v u q p hr total hv hu balance.symm hq hp order
    rw [add_comm q p, add_comm (q * _)] at h
    exact h

theorem bothSides (p q : ℝ)
    (hr : ∀ i ∈ t, 0 ≤ r i) (total : ∑ i ∈ t, r i = 1)
    (hu : ∀ i ∈ t, u i ∈ Set.Icc (0 : ℝ) 1)
    (hv : ∀ i ∈ t, v i ∈ Set.Icc (0 : ℝ) 1)
    (balance : ∑ i ∈ t, u i = ∑ i ∈ t, v i)
    (hp : ∑ i ∈ t, r i * u i = p) (hq : ∑ i ∈ t, r i * v i = q) :
    max (pairCost p q) (pairCost (1-p) (1-q)) ≤
      log (t.card : ℝ) + ∑ i ∈ t, r i * log (r i) := by
  refine max_le (sharp t r u v p q hr total hu hv balance hp hq) ?_
  apply sharp t r (fun i => 1-u i) (fun i => 1-v i) (1-p) (1-q) hr total
  · intro i hi
    exact ⟨sub_nonneg.mpr (hu i hi).2, sub_le_self _ (hu i hi).1⟩
  · intro i hi
    exact ⟨sub_nonneg.mpr (hv i hi).2, sub_le_self _ (hv i hi).1⟩
  · rw [sum_sub_distrib, sum_sub_distrib, balance]
  · simp only [mul_sub, mul_one, sum_sub_distrib, total, hp]
  · simp only [mul_sub, mul_one, sum_sub_distrib, total, hq]

end Deficit435

#print axioms Deficit435.tangent
#print axioms Deficit435.logMix
#print axioms Deficit435.logPair
#print axioms Deficit435.entropyTangent
#print axioms Deficit435.scalar
#print axioms Deficit435.weighted
#print axioms Deficit435.normalized
#print axioms Deficit435.sharpOrdered
#print axioms Deficit435.sharp
#print axioms Deficit435.bothSides
