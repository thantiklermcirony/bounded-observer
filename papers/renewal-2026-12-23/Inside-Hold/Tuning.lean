import Modes
noncomputable section
open Finset
namespace Tuning

theorem trapped {ι : Type} [Fintype ι] (x f : ι → ℝ)
    (mass : (∑ i, x i) ≤ 1)
    (cap : ∀ i, f i ≤ x i * (1-x i))
    (j : ι) (w : ℝ) (hp : 0 ≤ w) (hw : w ≤ x j) :
    ∑ i, f i ≤ 1-w^2 := by
  have one : w^2 ≤ ∑ i, x i ^ 2 :=
    (pow_le_pow_left₀ hp hw 2).trans
      (single_le_sum (f := fun i => x i ^ 2) (fun i _ => sq_nonneg _) (mem_univ j))
  calc
    _ ≤ ∑ i, (x i - x i^2) := by
      refine sum_le_sum (fun i _ => (cap i).trans ?_)
      linarith
    _ = (∑ i, x i) - (∑ i, x i^2) := by rw [sum_sub_distrib]
    _ ≤ _ := sub_le_sub mass one

theorem slow (w gap g : ℝ) (hg : 0 < gap)
    (h : (1-w)*gap^2 ≤ w*g^2) : gap^2/(gap^2+g^2) ≤ w := by
  rw [div_le_iff₀ (by positivity)]
  nlinarith

theorem detuned {ι : Type} [Fintype ι] (x f : ι → ℝ)
    (mass : (∑ i, x i) ≤ 1)
    (cap : ∀ i, f i ≤ x i * (1-x i))
    (j : ι) (p : ℝ)
    (resolvent : (1-p)*(48/100)^2 ≤ p*(13/100)^2)
    (overlap : p ≤ x j) :
    (1+∑ i, f i)/2 < 567/1000 := by
  have rel := (slow p _ _ (by norm_num) resolvent).trans overlap
  have h := trapped x f mass cap j _ (by norm_num) rel
  linarith

theorem reference (c d x : ℝ) (s : ℝ) (hb : s^2=1) :
    s * ((-s*c)*d) + x = -c*d+x := by
  linear_combination -c*d*hb

theorem shape (r : ℝ) (a : ℝ) :
    (1+r^2+2*r*a) - (1-a^2) = (r+a)^2 := by ring

theorem cap (m x : ℝ) (h : 0 < m) (w : 0 ≤ x) (a : ℝ)
    (p : a ≤ 1) : 2*a/(m+x) ≤ 2/m := by
  rw [div_le_div_iff₀ (by positivity) h]
  nlinarith

end Tuning

#print axioms Tuning.trapped
#print axioms Tuning.slow
#print axioms Tuning.detuned
#print axioms Tuning.reference
#print axioms Tuning.shape
#print axioms Tuning.cap
