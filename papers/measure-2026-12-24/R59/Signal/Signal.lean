import Mathlib.MeasureTheory.Integral.Bochner.Set
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
R59. The wave integral estimates, Gaussian covariance formula and the
plateau geometry are hypotheses. The integral and error margins below
apply to any integrable gate source satisfying these bounds.
No limiting quantum field or detector realization is formalized here.
-/
noncomputable section
open MeasureTheory
namespace Signal

/-- Slab contraction from the free propagation and gate durations. -/
def L : ℝ := 1/8*(16/100)^2 + 100*(2/100)^2

/-- Uniform wave margin on the support of the coupling. M bounds the
solution and err is the absolute change from free propagation. -/
theorem source_margin {M err Y : ℝ} (hM : M ≤ 16/100 + L*M)
    (he : err ≤ L*M) (hY : 5/100 - err ≤ Y) :
    err < 73/10000 ∧ 427/10000 < Y := by
  unfold L at *
  constructor <;> linarith

/-- Y is the sign-corrected rescaled difference restricted to the gate
support. r is sqrt(t). The inner rectangle has area 0.01 * 0.02.
The outside of the gate has zero coupling. -/
theorem integrated_source {X : Type*} [MeasurableSpace X] {μ : Measure X}
    [IsFiniteMeasure μ] {core : Set X} {r lam Y : X → ℝ} {M err : ℝ}
    (hc : MeasurableSet core) (ha : μ.real core = 1/100 * (2/100))
    (hr : ∀ x, 1 ≤ r x) (hl : ∀ x, 0 ≤ lam x)
    (hplateau : ∀ x ∈ core, lam x = 100)
    (hM : M ≤ 16/100 + L*M) (he : err ≤ L*M)
    (hY : ∀ x, lam x ≠ 0 → 5/100 - err ≤ Y x)
    (hi : Integrable (fun x => r x * lam x * Y x) μ) :
    854/1000000 ≤ ∫ x, r x * lam x * Y x ∂μ := by
  let f : X → ℝ := fun _ => 100 * (427/10000)
  have hfi : Integrable (core.indicator f) μ := (integrable_const _).indicator hc
  have hle : core.indicator f ≤ (fun x => r x * lam x * Y x) := by
    intro x
    have h := hr x
    by_cases hx : x ∈ core
    · rw [Set.indicator_of_mem hx]
      have heq := hplateau x hx
      have hy := (source_margin hM he (hY x (by rw [heq]; norm_num))).2
      dsimp only [f]
      rw [heq]
      nlinarith
    · rw [Set.indicator_of_notMem hx]
      by_cases hz : lam x = 0
      · simp [hz]
      have hy := (source_margin hM he (hY x hz)).2
      exact mul_nonneg (mul_nonneg (by linarith) (hl x)) (by linarith)
  have bound := integral_mono hfi hi hle
  unfold f at bound
  rw [integral_indicator_const _ hc, ha, smul_eq_mul] at bound
  linarith

/-- Bound the linear functional on arbitrary unit launch data. N is
the supremum of the L² norm of the scaled difference. -/
theorem operator_bound {N C : ℝ} (hN : N ≤ 2*Real.sqrt 2 + L*N)
    (hc : C ≤ Real.sqrt (5/4) + Real.sqrt (116/100)*100*(2/100)*(2/10)*N) :
    C < 24/10 := by
  have h₁ : Real.sqrt 2 < 1415/1000 := (Real.sqrt_lt' (by norm_num)).mpr (by norm_num)
  have h₂ : Real.sqrt (5/4) < 1119/1000 := (Real.sqrt_lt' (by norm_num)).mpr (by norm_num)
  have h₃ : Real.sqrt (116/100) < 1078/1000 := (Real.sqrt_lt' (by norm_num)).mpr (by norm_num)
  unfold L at hN
  have h : N < 296/100 := by linarith
  have hu := mul_le_mul_of_nonneg_left h.le (Real.sqrt_nonneg (116/100))
  linarith

/-- The centered Gaussian law gives variance eta/2 times the squared
functional norm. Here eta = 10^-8. -/
theorem variance_margin {C m V : ℝ} (hC : 0 ≤ C) (hc : C < 24/10)
    (hm : 854/1000000 ≤ m) (hv : V = C^2/2/100000000) :
    V < (24/10)^2/2/100000000 ∧ 5*Real.sqrt V < m := by
  have v : V < (24/10)^2/2/100000000 := by nlinarith
  have h : Real.sqrt V < (854/1000000)/5 :=
    (Real.sqrt_lt' (by norm_num)).mpr (by linarith)
  exact ⟨v, by linarith⟩

/-- Common probe offsets cancel for opposite rotations. -/
theorem probe_difference {H s : ℝ} (hH : H ≠ 0) (hs : s ≠ 0)
    (c B₁ B₂ M₁ M₂ offset : ℝ) :
    ((c*(offset+B₁)+s*M₁) - (c*(offset+B₂)-s*M₂))/(2*H*s) =
    (M₁+M₂)/(2*H) + c/(2*H*s)*(B₁-B₂) := by
  field_simp
  ring

/-- At unit gain, bound the probe variance after the independent
difference noise. Assumes the Fourier integral estimate I ≤ 1.41. -/
theorem probe_margin {V m I : ℝ} (hv : V < (24/10)^2/2/100000000)
    (hm : 854/1000000 ≤ m) (hi : I ≤ 141/100) :
    (488/100)*Real.sqrt (V + I/8/100000000) < m := by
  have h : Real.sqrt (V+I/8/100000000) < (854/1000000)/(488/100) :=
    (Real.sqrt_lt' (by norm_num)).mpr (by linarith)
  linarith

/-- WKB logarithmic derivatives. X is the transverse part of the
squared frequency. hp, hpp are the first and second differentiated
identities from W² = k² + X, with X' = 2dX. -/
theorem frequency_ratios {W Wp Wpp X d dp : ℝ}
    (hW : W ≠ 0) (hp : W*Wp = X*d)
    (hpp : W*Wpp+Wp^2 = X*(dp+2*d^2)) :
    let r := X/W^2
    Wp/W = r*d ∧ Wpp/W = r*dp + (2*r-r^2)*d^2 := by
  dsimp only
  constructor
  · field_simp
    linarith
  · have hsq := congrArg (fun x : ℝ => x^2) hp
    have hs := congrArg (fun x : ℝ => W^2*x) hpp
    field_simp
    linarith only [hsq,hs]

/-- With dt phase speed W, Z = sqrt(W)Y, the expression V equals Z_s
and its t derivative is -W(1+R)Z. Here a is the extra 1/(4t²).
The square root u and its derivative are supplied at the point. -/
theorem mode_rescale {W D u Y P : ℝ → ℝ} {x a dd : ℝ}
    (hu : u x ≠ 0) (hw : u x^2 = W x)
    (dW : HasDerivAt W (D x) x) (dD : HasDerivAt D dd x)
    (du : HasDerivAt u (D x/(2*u x)) x)
    (dY : HasDerivAt Y (P x) x)
    (dP : HasDerivAt P (-((W x)^2+a)*Y x) x) :
    let V := fun z => ((D z/(2*u z))*Y z+u z*P z)/W z
    let R := a/W x^2-dd/(2*W x^3)+3*D x^2/(4*W x^4)
    HasDerivAt (fun z => u z*Y z) (W x * V x) x ∧
    HasDerivAt V (-W x*(1+R)*(u x*Y x)) x := by
  have hW : W x ≠ 0 := by rw [← hw]; exact pow_ne_zero _ hu
  have hv : 2*u x ≠ 0 := by positivity
  dsimp only
  constructor
  · rw [mul_div_cancel₀ _ hW]
    exact du.fun_mul dY
  · have dq := (dD.fun_div (du.const_mul 2) hv).fun_mul dY
    convert (dq.fun_add (du.fun_mul dP)).fun_div dW hW using 1
    rw [← hw]
    field_simp
    ring

#print axioms source_margin
#print axioms integrated_source
#print axioms operator_bound
#print axioms variance_margin
#print axioms probe_difference
#print axioms probe_margin
#print axioms frequency_ratios
#print axioms mode_rescale
end Signal
