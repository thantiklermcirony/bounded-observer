import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace Finite434

open Finset

def gap (x c s a b : ℝ) : ℝ := (a-c)^2 + (b-x*s)^2

noncomputable def repair (x : ℝ) : ℝ :=
  (2*x/(1+x^2)-x)^2 + (x*2*x/(1+x^2)-1)^2

theorem gapNonnegative (x c s a b : ℝ) : 0 ≤ gap x c s a b :=
  add_nonneg (sq_nonneg _) (sq_nonneg _)

theorem exactGap (x c s a b : ℝ) (hc : c^2 + s^2 = 1) (ha : a^2 + b^2 = 1) :
    2*(1+c^2+x^2*s^2)*gap x c s a b - s^4*(x^2-1)^2 =
      (gap x c s a b)^2 + 4*(a*x*s-b*c)^2 := by
  have diff : a^2 + b^2 - c^2 - x^2*s^2 = -(s^2*(x^2-1)) := by
    linarith
  have ident :
      2*(a^2+b^2+c^2+x^2*s^2)*gap x c s a b -
        (a^2+b^2-c^2-x^2*s^2)^2 =
        (gap x c s a b)^2 + 4*(a*x*s-b*c)^2 := by
    unfold gap
    ring
  rw [diff, ha] at ident
  linarith only [ident]

theorem intervalBound (x c s a b : ℝ) (hc : c^2 + s^2 = 1) (ha : a^2 + b^2 = 1) :
    s^4 * (x^2-1)^2 ≤ 2*(1+c^2)*(1+x^2)*gap x c s a b := by
  have d := gapNonnegative x c s a b
  have coeff : 2*(1+c^2+x^2*s^2) ≤ 2*(1+c^2)*(1+x^2) := by
    have h : s^2 ≤ 1 := by linarith [sq_nonneg c]
    linarith only [mul_le_mul_of_nonneg_left h (sq_nonneg x), sq_nonneg (c*x)]
  refine le_trans ?_ (mul_le_mul_of_nonneg_right coeff d)
  linarith only [exactGap x c s a b hc ha, sq_nonneg (gap x c s a b),
    sq_nonneg (a*x*s-b*c)]

theorem uniformBound (x c s a b : ℝ) (hc : c^2 + s^2 = 1) (ha : a^2 + b^2 = 1) :
    s^4 * (x^2-1)^2 ≤ 4*(1+x^2)*gap x c s a b := by
  have h : 2*(1+c^2) ≤ 4 := by linarith [sq_nonneg s]
  exact le_trans (intervalBound x c s a b hc ha)
    (mul_le_mul_of_nonneg_right
      (mul_le_mul_of_nonneg_right h (add_nonneg zero_le_one (sq_nonneg x)))
      (gapNonnegative x c s a b))

theorem factorTwo (x c s a b : ℝ) (hc : c^2 + s^2 = 1) (ha : a^2 + b^2 = 1)
    (regime : 0 ≤ c^2*(x^2-1)) :
    s^4 * (x^2-1)^2 ≤ 2*(1+x^2)*gap x c s a b := by
  have coeff : 2*(1+c^2+x^2*s^2) ≤ 2*(1+x^2) := by
    linarith only [regime, congrArg (fun y : ℝ => x^2*y) hc]
  refine le_trans ?_ (mul_le_mul_of_nonneg_right coeff (gapNonnegative x c s a b))
  linarith only [exactGap x c s a b hc ha, sq_nonneg (gap x c s a b),
    sq_nonneg (a*x*s-b*c)]

-- The zero frequency permits a = 1 and b = 0 for every angle.
theorem zeroFrequency (c s : ℝ) (hc : c^2 + s^2 = 1) :
    s^4 * ((0 : ℝ)^2-1)^2 = (1+c)^2 * gap 0 c s 1 0 := by
  have h : s^2 = (1+c)*(1-c) := by linarith
  unfold gap
  linarith only [congrArg (fun y : ℝ => y^2) h]

theorem counterexample :
    ∃ x c s a b : ℝ, c^2+s^2 = 1 ∧ a^2+b^2 = 1 ∧
      2*(1+x^2)*gap x c s a b < s^4*(x^2-1)^2 := by
  refine ⟨0, 4/5, 3/5, 1, 0, ?_⟩
  norm_num [gap]

theorem repairIdentity (x : ℝ) : repair x = (x^2-1)^2 / (1+x^2) := by
  have hp : 0 < 1+x^2 := add_pos_of_pos_of_nonneg zero_lt_one (sq_nonneg x)
  unfold repair
  field_simp
  ring

theorem weightedRepair {ι : Type*} (t : Finset ι) (w x a b : ι → ℝ)
    (c s : ℝ) (hc : c^2 + s^2 = 1) (hw : ∀ i ∈ t, 0 ≤ w i)
    (ha : ∀ i ∈ t, (a i)^2 + (b i)^2 = 1) :
    s^4 * (∑ i ∈ t, w i * repair (x i)) ≤
      2*(1+c^2) * (∑ i ∈ t, w i * gap (x i) c s (a i) (b i)) := by
  rw [Finset.mul_sum, Finset.mul_sum]
  refine Finset.sum_le_sum ?_
  intro i hi
  have hp : 0 < 1+(x i)^2 := add_pos_of_pos_of_nonneg zero_lt_one (sq_nonneg _)
  rw [repairIdentity, ← mul_assoc, ← mul_div_assoc, div_le_iff₀ hp]
  linarith only [mul_le_mul_of_nonneg_left
    (intervalBound (x i) c s (a i) (b i) hc (ha i hi)) (hw i hi)]

theorem detector {ι : Type*} (t : Finset ι) (w x a b : ι → ℝ)
    (c s p η : ℝ) (hc : c^2 + s^2 = 1) (hw : ∀ i ∈ t, 0 ≤ w i)
    (ha : ∀ i ∈ t, (a i)^2 + (b i)^2 = 1)
    (hp : 4*p = ∑ i ∈ t, w i * gap (x i) c s (a i) (b i))
    (he : η^2 = ∑ i ∈ t, w i * repair (x i)) :
    η^2 * s^4 ≤ 16*p := by
  have hn : 0 ≤ ∑ i ∈ t, w i * gap (x i) c s (a i) (b i) :=
    Finset.sum_nonneg fun i hi => mul_nonneg (hw i hi) (gapNonnegative _ _ _ _ _)
  have hb : 2*(1+c^2) ≤ 4 := by linarith only [hc, sq_nonneg s]
  rw [mul_comm, he]
  refine le_trans (weightedRepair t w x a b c s hc hw ha) ?_
  refine le_trans (mul_le_mul_of_nonneg_right hb hn) ?_
  rw [← hp]
  exact le_of_eq (by ring)

end Finite434

#print axioms Finite434.gapNonnegative
#print axioms Finite434.exactGap
#print axioms Finite434.intervalBound
#print axioms Finite434.uniformBound
#print axioms Finite434.factorTwo
#print axioms Finite434.zeroFrequency
#print axioms Finite434.counterexample
#print axioms Finite434.repairIdentity
#print axioms Finite434.weightedRepair
#print axioms Finite434.detector
