import Mathlib
noncomputable section
open Finset
namespace Price

/-- a,b: initially wrong masses. c,d: initially correct. e,f: unused. -/
def cost (a b c d e f : ℝ) := (a+c)*(a+d+f) + (b+d)*(b+c+e)

theorem line (u s z b : ℝ) (h : 0 ≤ u^2 - 2*u + 1/2)
    (hb : 0 ≤ b) (hi : z+2*b ≤ s) :
    2*u*s*(z+2*b) - u^2*s^2 ≤ z^2 + b*(s+z) := by
  by_cases p : 0 ≤ s+z-4*u*s
  · nlinarith only [sq_nonneg (z-u*s),mul_nonneg hb p]
  · push Not at p
    nlinarith only [mul_nonneg (sub_nonneg.mpr hi) (neg_nonneg.mpr p.le),
      mul_nonneg h (sq_nonneg s),sq_nonneg z]

theorem ordered (u a b c d e f : ℝ)
    (hu : 2*u ≤ 1) (hh : 0 ≤ u^2 - 2*u + 1/2)
    (o : b ≤ a) (hb : 0 ≤ b)
    (hc : 0 ≤ c) (hd : 0 ≤ d) (he : 0 ≤ e) (hf : 0 ≤ f)
    (unit : a+b+c+d+e+f = 1) :
    2*u*(a+b) - u^2*(a+b+e+f) ≤ cost a b c d e f := by
  let s := a+b+e+f
  have w : 0 ≤ a+b := by linarith
  have z := line u s (a-b) b hh hb (by dsimp [s];linarith)
  have hs : s+(c+d)=1 := by dsimp [s];linarith
  have k : 0 ≤ s := by dsimp [s];linarith
  have dep : 0 ≤ c+d := by positivity
  calc
    _ = 2*u*s*(a+b) - u^2*s^2 + 2*u*(c+d)*(a+b) - u^2*s*(c+d) := by
      change 2*u*(a+b)-u^2*s = _
      linear_combination (u^2*s-2*u*(a+b))*hs
    _ ≤ (a-b)^2+b*(s+(a-b))+(c+d)*(a+b) := by
      nlinarith only [z,mul_nonneg (mul_nonneg (sq_nonneg u) k) dep,
        mul_le_mul_of_nonneg_right hu (mul_nonneg dep w)]
    _ ≤ _ := by
      unfold cost
      dsimp [s]
      nlinarith only [mul_nonneg (sub_nonneg.mpr o) hf, mul_nonneg hc hf,
        mul_nonneg hd he, mul_nonneg hc hd]

theorem cell (u a b c d e f : ℝ)
    (hu : 2*u ≤ 1) (hh : 0 ≤ u^2 - 2*u + 1/2)
    (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hc : 0 ≤ c) (hd : 0 ≤ d) (he : 0 ≤ e) (hf : 0 ≤ f)
    (unit : a+b+c+d+e+f = 1) :
    2*u*(a+b) - u^2*(a+b+e+f) ≤ cost a b c d e f := by
  rcases le_total b a with h|h
  · exact ordered u a b c d e f hu hh h hb hc hd he hf unit
  · have r := ordered u b a d c f e hu hh h ha hd hc hf he (by linarith)
    unfold cost at *
    linarith

theorem one {ι : Type} [Fintype ι] (a b c d e f : ι → ℝ)
    (u r D : ℝ) (hu : 2*u ≤ 1) (hh : 0 ≤ u^2 - 2*u + 1/2)
    (ok : ∀ i, 0 ≤ a i ∧ 0 ≤ b i ∧ 0 ≤ c i ∧ 0 ≤ d i ∧ 0 ≤ e i ∧ 0 ≤ f i)
    (norm : ∀ i, a i+b i+c i+d i+e i+f i = 1)
    (wrong : ∑ i, (a i+b i) = r) (avail : ∑ i, (a i+b i+e i+f i) = D-r) :
    2*u*r - u^2*(D-r) ≤ ∑ i, cost (a i) (b i) (c i) (d i) (e i) (f i) := by
  rw [← avail, ← wrong, Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib]
  refine Finset.sum_le_sum (fun i _ => ?_)
  obtain ⟨ha,hb,hc,hd,he,hf⟩ := ok i
  exact cell _ _ _ _ _ _ _ hu hh ha hb hc hd he hf (norm i)

theorem onePair (u : ℝ) (hu : u^2-2*u+1/2 = 0) (r : ℝ) :
    2*u*r - u^2*(2*r-r) = r/2 := by
  linear_combination -r*hu

theorem corner : 2*(1-Real.sqrt 2/2) ≤ 1 ∧
    (1-Real.sqrt 2/2)^2 - 2*(1-Real.sqrt 2/2)+1/2 = 0 := by
  have h := Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 2)
  constructor <;> nlinarith [Real.sqrt_nonneg 2]

end Price

#print axioms Price.line
#print axioms Price.ordered
#print axioms Price.cell
#print axioms Price.one
#print axioms Price.onePair
#print axioms Price.corner
