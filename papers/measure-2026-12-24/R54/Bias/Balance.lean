import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
import Mathlib.MeasureTheory.Integral.Prod
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Tactic.Ring

/-!
Zero spatial mean for independently driven patches. In the intended application
the potential on a patch is S times W_j, with the derivative taken after
multiplication. A coordinate chart orders the transverse variables first.
-/

noncomputable section
namespace Balance
open MeasureTheory Set

variable {a b : ℝ}

/-- One axis. The first derivative has matching boundary values, as happens
for compactly supported smooth potentials inside the cell or periodic data. -/
theorem line (f D : ℝ → ℝ)
    (hD : ∀ x ∈ uIcc a b, HasDerivAt (deriv f) (D x) x)
    (hi : IntervalIntegrable D volume a b)
    (hb : deriv f a = deriv f b) :
    (∫ x in a..b, D x) = 0 := by
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hD hi, hb, sub_self]

variable {X Z : Type*} [MeasurableSpace X] [MeasurableSpace Z]
    {μ : Measure X} {ν : Measure Z} [SFinite ν]

/-- A product chart may permute the axes. Apply Fubini and then the
one-dimensional fundamental theorem on each line. -/
theorem axis (hab : a ≤ b) (chart : Z × ℝ → X)
    (hc : MeasurePreserving chart (ν.prod (volume.restrict (Ioc a b))) μ)
    (F D : X → ℝ) (hi : Integrable D μ)
    (hd : ∀ z, ∀ x ∈ uIcc a b, HasDerivAt (deriv (fun t => F (chart (z,t))))
      (D (chart (z,x))) x)
    (hint : ∀ z, IntervalIntegrable (fun x => D (chart (z,x))) volume a b)
    (hb : ∀ z, deriv (fun t => F (chart (z,t))) a = deriv (fun t => F (chart (z,t))) b) :
    (∫ x, D x ∂μ) = 0 := by
  have hmap : AEStronglyMeasurable D (Measure.map chart (ν.prod (volume.restrict (Ioc a b)))) :=
    hc.map_eq.symm ▸ hi.aestronglyMeasurable
  have hsum : ∀ z, (∫ x in Ioc a b, D (chart (z,x))) = 0 := by
    intro z
    rw [← intervalIntegral.integral_of_le hab]
    exact line _ _ (hd z) (hint z) (hb z)
  calc
    _ = ∫ y, D y ∂(Measure.map chart (ν.prod (volume.restrict (Ioc a b)))) := by rw [hc.map_eq]
    _ = ∫ z, ∫ x in Ioc a b, D (chart (z,x)) ∂volume ∂ν := by
      rw [integral_map hc.aemeasurable hmap]
      exact integral_prod (D ∘ chart) (hc.integrable_comp_of_integrable hi)
    _ = 0 := by simp only [hsum, integral_zero]

variable {J I : Type*} [Fintype J] [Fintype I]

/-- D j i is the second derivative of F j in direction i. -/
def patch (r : ℝ) (D : J → I → X → ℝ) (j : J) (x : X) : ℝ :=
  -(r^2) * ∑ i, D j i x

/-- Each coefficient can vary separately in time. There is no time
integration or matching of patch clocks in this spatial identity. -/
theorem spatial (hab : a ≤ b) (chart : I → Z × ℝ → X)
    (hc : ∀ i, MeasurePreserving (chart i) (ν.prod (volume.restrict (Ioc a b))) μ)
    (F : J → X → ℝ) (D : J → I → X → ℝ) (hi : ∀ j i, Integrable (D j i) μ)
    (hd : ∀ j i z, ∀ x ∈ uIcc a b, HasDerivAt (deriv (fun t => F j (chart i (z,t))))
      (D j i (chart i (z,x))) x)
    (hint : ∀ j i z, IntervalIntegrable (fun x => D j i (chart i (z,x))) volume a b)
    (hb : ∀ j i z, deriv (fun t => F j (chart i (z,t))) a =
      deriv (fun t => F j (chart i (z,t))) b)
    (r : ℝ) (c : J → ℝ → ℝ) (time : ℝ) :
    (∫ x, ∑ j, c j time * patch r D j x ∂μ) = 0 := by
  have hzero : ∀ j i, (∫ x, D j i x ∂μ) = 0 :=
    fun j i => axis hab (chart i) (hc i) (F j) (D j i) (hi j i) (hd j i) (hint j i) (hb j i)
  have hpatch : ∀ j, Integrable (patch r D j) μ := by
    intro j
    exact (integrable_finsetSum Finset.univ (fun i _ => hi j i)).const_mul (-(r^2))
  rw [integral_finsetSum Finset.univ (fun j _ => (hpatch j).const_mul (c j time))]
  apply Finset.sum_eq_zero
  intro j _
  rw [integral_const_mul]
  unfold patch
  rw [integral_const_mul, integral_finsetSum Finset.univ (fun i _ => hi j i)]
  simp only [hzero, Finset.sum_const_zero, mul_zero]

/-- Along each coordinate line the differentiated patches reconstruct the
intended second derivative on a common drive. The partition only needs to
sum to one where S is nonzero. -/
theorem reconstruct (S : ℝ → ℝ) (W : J → ℝ → ℝ)
    (hw : ∀ x, S x ≠ 0 → ∑ j, W j x = 1)
    (h₁ : ∀ j, Differentiable ℝ (fun t => S t * W j t))
    (h₂ : ∀ j, Differentiable ℝ (deriv (fun t => S t * W j t)))
    (x : ℝ) :
    ∑ j, deriv (deriv (fun t => S t * W j t)) x = deriv (deriv S) x := by
  let F : J → ℝ → ℝ := fun j t => S t * W j t
  have h : (fun t => ∑ j, F j t) = S := by
    funext t
    unfold F
    rw [← Finset.mul_sum]
    by_cases hS : S t = 0
    · rw [hS, zero_mul]
    · rw [hw t hS, mul_one]
  have d : (fun t => ∑ j, deriv (F j) t) = deriv S := by
    funext t
    rw [← deriv_fun_sum (A := F) (fun i _ => h₁ i t), h]
  rw [← deriv_fun_sum (A := fun j => deriv (F j)) (fun i _ => h₂ i x), d]

/-- The polynomial formulas on the active pulse interval, before any cutoff. -/
def primitive (s : ℝ) : ℝ := -(1-(2*s-1)^2)^4 / 16
def pulse (s : ℝ) : ℝ := (2*s-1)*(1-(2*s-1)^2)^3

theorem pulse_derivative (s : ℝ) : HasDerivAt primitive (pulse s) s := by
  have h₁ := ((hasDerivAt_id' s).const_mul 2).sub_const 1
  have h₂ := (h₁.pow 2).const_sub 1
  unfold primitive pulse
  convert ((h₂.pow 4).neg.div_const 16) using 1
  simp only [Pi.pow_apply]
  ring

theorem pulse_balance : (∫ s in (0:ℝ)..1, pulse s) = 0 := by
  have h : Continuous pulse := by unfold pulse; fun_prop
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt (fun s _ => pulse_derivative s)
    (h.intervalIntegrable 0 1)]
  norm_num [primitive]

#print axioms line
#print axioms axis
#print axioms spatial
#print axioms reconstruct
#print axioms pulse_derivative
#print axioms pulse_balance

end Balance
end
