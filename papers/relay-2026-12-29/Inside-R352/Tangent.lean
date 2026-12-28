import Mathlib.Analysis.InnerProductSpace.LinearMap
import Mathlib.Analysis.Calculus.Deriv.Slope
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! R352. A short-time test of tangent alignment.
Base, setting and sequential losses use the same launch port. The sequential
denominator is the square of each individual duration, not of their sum. -/

namespace Tangent352
noncomputable section

open Filter Topology

/-- B, S, J are base, setting and joint loss coefficients. -/
def score (a B S J : ℝ) := (1+a)*S + a*(1+a)*B - a*J

section Quadratic

variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]

/-- For complex signals take the underlying real inner product. -/
theorem residual (x y : V) (a : ℝ) :
    score a (‖x‖^2) (‖y‖^2) (‖x+y‖^2) = ‖y-a • x‖^2 := by
  rw [score,norm_add_sq_real,norm_sub_sq_real,real_inner_smul_right,real_inner_comm y x,
    norm_smul,Real.norm_eq_abs,mul_pow,sq_abs]
  ring

theorem positive (x y : V) (a : ℝ) :
    0 ≤ score a (‖x‖^2) (‖y‖^2) (‖x+y‖^2) := by
  rw [residual]; exact sq_nonneg _

theorem exact_test (x y : V) (a : ℝ) :
    score a (‖x‖^2) (‖y‖^2) (‖x+y‖^2) = 0 ↔ y = a • x := by
  rw [residual,sq_eq_zero_iff,norm_eq_zero,sub_eq_zero]

theorem score_error {a B S J b s j ε₀ ε₁ ε₂ : ℝ} (ha : 0 ≤ a)
    (hb : |B-b| ≤ ε₀) (hs : |S-s| ≤ ε₁) (hj : |J-j| ≤ ε₂) :
    |score a B S J - score a b s j| ≤ (1+a)*ε₁ + a*(1+a)*ε₀ + a*ε₂ := by
  unfold score
  rw [show (1+a)*S+a*(1+a)*B-a*J-((1+a)*s+a*(1+a)*b-a*j) =
      ((1+a)*(S-s)+a*(1+a)*(B-b))-a*(J-j) by ring]
  apply le_trans (abs_sub _ _)
  refine add_le_add ((abs_add_le _ _).trans ?_) ?_
  · rw [abs_mul,abs_mul,abs_of_nonneg (by positivity : 0 ≤ 1+a),
      abs_of_nonneg (by positivity : 0 ≤ a*(1+a))]
    exact add_le_add (mul_le_mul_of_nonneg_left hs (by positivity))
      (mul_le_mul_of_nonneg_left hb (by positivity))
  · rw [abs_mul,abs_of_nonneg ha]
    exact mul_le_mul_of_nonneg_left hj ha

/-- At any nonnegative candidate scale, even one fitted from noisy coefficients. -/
theorem robust (x y : V) {a b s j ε : ℝ} (ha : 0 ≤ a)
    (hb : |‖x‖^2-b| ≤ ε) (hs : |‖y‖^2-s| ≤ ε) (hj : |‖x+y‖^2-j| ≤ ε) :
    ‖y-a • x‖ ≤ √(score a b s j + (1+3*a+a^2)*ε) := by
  have z := score_error ha hb hs hj
  rw [residual] at z
  apply Real.le_sqrt_of_sq_le
  linarith [(abs_le.mp z).2]

def fit (B S : ℝ) := √(S/B)

omit [InnerProductSpace ℝ V] in
theorem fit_eq (x y : V) :
    fit (‖x‖^2) (‖y‖^2) = ‖y‖/‖x‖ := by
  rw [fit,← div_pow,Real.sqrt_sq (by positivity)]

theorem recover {x y : V} (hx : x ≠ 0) {a : ℝ} (ha : 0 ≤ a) (h : y = a • x) :
    fit (‖x‖^2) (‖y‖^2) = a := by
  rw [fit_eq x,h,norm_smul,Real.norm_eq_abs,abs_of_nonneg ha,
    mul_div_cancel_right₀ _ (norm_ne_zero_iff.mpr hx)]

theorem fitted {x : V} (hx : x ≠ 0) (y : V) :
    let a := fit (‖x‖^2) (‖y‖^2)
    ‖y-a • x‖^2 = a*((‖x‖+‖y‖)^2-‖x+y‖^2) := by
  dsimp only
  rw [← residual,score,fit_eq x]
  have n := norm_ne_zero_iff.mpr hx
  field_simp
  ring

theorem saturation {x y : V} (hx : x ≠ 0) (hy : y ≠ 0) :
    ‖x+y‖^2 = (‖x‖+‖y‖)^2 ↔ y = fit (‖x‖^2) (‖y‖^2) • x := by
  have h := fitted hx y
  have f : 0 < fit (‖x‖^2) (‖y‖^2) := by rw [fit_eq x]; positivity
  rw [← sub_eq_zero (a:=y),← norm_eq_zero,← sq_eq_zero_iff,h,
    mul_eq_zero,or_iff_right f.ne',sub_eq_zero,eq_comm]


theorem root_error {p b ε : ℝ} (hp : 0 ≤ p) (hb : 0 ≤ b)
    (h : |p^2-b| ≤ ε) : |p-√b| ≤ √ε := by
  rw [abs_le] at h
  apply Real.le_sqrt_of_sq_le
  rw [sq_abs]
  have sq := Real.sq_sqrt hb
  rcases le_total p (√b) with u|u
  · nlinarith [mul_nonneg hp (sub_nonneg.mpr u)]
  · nlinarith [mul_nonneg (Real.sqrt_nonneg b) (sub_nonneg.mpr u)]

omit [InnerProductSpace ℝ V] in
theorem fit_error {x : V} (hx : x ≠ 0) (y : V) {b s ε : ℝ} (hb : 0 < b) (hs : 0 ≤ s)
    (h₀ : |‖x‖^2-b| ≤ ε) (h₁ : |‖y‖^2-s| ≤ ε) :
    |fit (‖x‖^2) (‖y‖^2) - fit b s| * ‖x‖ ≤ (1+fit b s)*√ε := by
  have a : fit b s * √b = √s := by
    rw [fit, Real.sqrt_div hs,div_mul_cancel₀ _ (by positivity : √b ≠ 0)]
  have d : 0 ≤ fit b s := Real.sqrt_nonneg _
  have mult (m : ℝ) : |m| * ‖x‖ = |m*‖x‖| := by rw [abs_mul,abs_of_nonneg (norm_nonneg x)]
  rw [fit_eq x,mult,sub_mul,
    div_mul_cancel₀ _ (norm_ne_zero_iff.mpr hx)]
  calc
    _ ≤ |‖y‖-√s| + |√s-fit b s * ‖x‖| := abs_sub_le _ _ _
    _ ≤ √ε + fit b s * √ε := by
      refine add_le_add (root_error (norm_nonneg _) hs h₁) ?_
      rw [← a,← mul_sub,abs_mul,abs_of_nonneg d,abs_sub_comm]
      exact mul_le_mul_of_nonneg_left (root_error (norm_nonneg _) hb.le h₀) d
    _ = _ := by ring

end Quadratic

section Paths
variable {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]

theorem leading {f : ℝ → V} {v : V} (h₀ : f 0 = 0) (h : HasDerivAt f v 0) :
    Tendsto (fun t => ‖f t‖^2/t^2) (𝓝[≠] (0:ℝ)) (𝓝 (‖v‖^2)) := by
  have r := h.tendsto_slope_zero.norm.pow 2
  simpa only [zero_add,h₀,sub_zero,norm_smul,Real.norm_eq_abs,mul_pow,sq_abs,
    inv_pow,div_eq_mul_inv,mul_comm] using r

theorem one_step (P : V →L[ℝ] V) {U : ℝ → V →L[ℝ] V} {A : V →L[ℝ] V}
    {e : V} (hp : P e = 0) (hu : U 0 = ContinuousLinearMap.id ℝ V)
    (du : HasDerivAt U A 0) :
    Tendsto (fun t => ‖P (U t e)‖^2/t^2) (𝓝[≠] (0:ℝ)) (𝓝 (‖P (A e)‖^2)) := by
  have d := (hasDerivAt_const (0:ℝ) P).clm_apply (du.clm_apply (hasDerivAt_const (0:ℝ) e))
  simp only [show ∀ z : V, (0:V →L[ℝ] V) z = 0 from fun _ => rfl,map_zero,zero_add,add_zero] at d
  exact leading (by simpa only [hu,ContinuousLinearMap.id_apply] using hp) d

theorem two_steps (P : V →L[ℝ] V) {U W : ℝ → V →L[ℝ] V} {A B : V →L[ℝ] V}
    {e : V} (hp : P e = 0) (hu : U 0 = ContinuousLinearMap.id ℝ V)
    (hw : W 0 = ContinuousLinearMap.id ℝ V) (du : HasDerivAt U A 0)
    (dw : HasDerivAt W B 0) :
    Tendsto (fun t => ‖P (W t (U t e))‖^2/t^2) (𝓝[≠] (0:ℝ)) (𝓝 (‖P (A e)+P (B e)‖^2)) := by
  have d := (hasDerivAt_const (0:ℝ) P).clm_apply
    (dw.clm_apply (du.clm_apply (hasDerivAt_const (0:ℝ) e)))
  simp only [show ∀ z : V, (0:V →L[ℝ] V) z = 0 from fun _ => rfl,map_zero,zero_add,add_zero,hu,hw,
    ContinuousLinearMap.id_apply,map_add,add_comm (P (B e))] at d
  exact leading (by simpa only [hu,hw,ContinuousLinearMap.id_apply] using hp) d

end Paths


section Ports

variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℂ V]
local instance : InnerProductSpace ℝ V := InnerProductSpace.complexToReal

def away (e : V) : V →L[ℂ] V :=
  ContinuousLinearMap.id ℂ V - (innerSL ℂ e).smulRight e

theorem away_apply (e x : V) : away e x = x - inner ℂ e x • e := rfl

theorem blank {e : V} (he : ‖e‖ = 1) : away e e = 0 := by
  rw [away_apply,inner_self_eq_norm_sq_to_K,he]
  simp

theorem loss {e x : V} (he : ‖e‖ = 1) (hx : ‖x‖ = 1) :
    1 - ‖inner ℂ e x‖^2 = ‖away e x‖^2 := by
  rw [away_apply,norm_sub_sq (𝕜:=ℂ),inner_smul_right,← inner_conj_symm x e,
    norm_smul,hx,he]
  simp only [Complex.mul_conj,Complex.normSq_eq_norm_sq,show ∀ x : ℝ, RCLike.re (x:ℂ) = x from fun _ => rfl,mul_one]
  ring

def v (H : V → V) (e : V) := away e (H e)

theorem phase (x : V) : ‖-Complex.I • x‖ = ‖x‖ := by
  rw [norm_smul,norm_neg,Complex.norm_I,one_mul]

theorem sequential (e : V) (he : ‖e‖ = 1) (H K : V → V)
    {U W : ℝ → V →L[ℝ] V} {A B : V →L[ℝ] V}
    (hu : U 0 = ContinuousLinearMap.id ℝ V) (hw : W 0 = ContinuousLinearMap.id ℝ V)
    (du : HasDerivAt U A 0) (dw : HasDerivAt W B 0)
    (ha : A e = -Complex.I • H e) (hb : B e = -Complex.I • K e)
    (normal : ∀ t, ‖W t (U t e)‖ = 1) :
    Tendsto (fun t => (1-‖inner ℂ e (W t (U t e))‖^2)/t^2)
      (𝓝[≠] (0:ℝ)) (𝓝 (‖v H e+v K e‖^2)) := by
  have d := two_steps ((away e).restrictScalars ℝ) (e:=e) (blank he) hu hw du dw
  simp only [show ∀ x : V, (away e).restrictScalars ℝ x = away e x from fun _ => rfl,ha,hb,map_smul,← smul_add,phase] at d
  simp only [loss he (normal _),v]
  exact d


theorem single (e : V) (he : ‖e‖ = 1) (H : V → V)
    {U : ℝ → V →L[ℝ] V} {A : V →L[ℝ] V}
    (hu : U 0 = ContinuousLinearMap.id ℝ V) (du : HasDerivAt U A 0)
    (ha : A e = -Complex.I • H e) (normal : ∀ t, ‖U t e‖ = 1) :
    Tendsto (fun t => (1-‖inner ℂ e (U t e)‖^2)/t^2)
      (𝓝[≠] (0:ℝ)) (𝓝 (‖v H e‖^2)) := by
  have d := one_step ((away e).restrictScalars ℝ) (e:=e) (blank he) hu du
  simp only [show ∀ x : V, (away e).restrictScalars ℝ x = away e x from fun _ => rfl,
    ha,map_smul,phase] at d
  simp only [loss he (normal _),v]
  exact d


/-- Self-adjointness on the launch pair suffices. -/
theorem cross (H K : V → V) {e f : V} (he : ‖e‖ = 1) (hf : ‖f‖ = 1)
    (orth : inner ℂ f e = 0)
    (hH : inner ℂ (H f) e = inner ℂ f (H e))
    (hK : inner ℂ (K f) e = inner ℂ f (K e))
    (a b : ℝ) :
    |a-b| * ‖inner ℂ f (H e)‖ ≤ ‖v K e-a • v H e‖ + ‖v K f-b • v H f‖ := by
  let X := v K e-a • v H e
  let Y := v K f-b • v H f
  have ix : inner ℂ f X = inner ℂ f (K e) - (a:ℂ)*inner ℂ f (H e) := by
    change inner ℂ f (v K e - (a:ℂ) • v H e) = _
    simp only [v,away_apply,inner_sub_right,inner_smul_right,orth,mul_zero,sub_zero]
  have iy : inner ℂ Y e = inner ℂ f (K e) - (b:ℂ)*inner ℂ f (H e) := by
    change inner ℂ (v K f - (b:ℂ) • v H f) e = _
    simp only [v,away_apply,inner_sub_left,inner_smul_left,orth,mul_zero,sub_zero,
      Complex.conj_ofReal,hK,hH]
  have gap : inner ℂ Y e - inner ℂ f X = ((a-b:ℝ):ℂ) * inner ℂ f (H e) := by
    rw [ix,iy,Complex.ofReal_sub]; ring
  have bound := norm_sub_le (inner ℂ Y e) (inner ℂ f X)
  rw [gap,norm_mul,Complex.norm_real,Real.norm_eq_abs,add_comm] at bound
  refine bound.trans (add_le_add ?_ ?_)
  · simpa only [hf,one_mul] using norm_inner_le_norm (𝕜:=ℂ) f X
  · simpa only [he,mul_one] using norm_inner_le_norm (𝕜:=ℂ) Y e

theorem distinct (H K : V → V) {e f : V} (he : ‖e‖ = 1) (hf : ‖f‖ = 1)
    (orth : inner ℂ f e = 0)
    (hH : inner ℂ (H f) e = inner ℂ f (H e))
    (hK : inner ℂ (K f) e = inner ℂ f (K e))
    {a b : ℝ} (diff : a ≠ b) (ae : v K e = a • v H e) (bf : v K f = b • v H f) :
    inner ℂ f (H e) = 0 ∧ inner ℂ f (K e) = 0 := by
  have q := cross H K he hf orth hH hK a b
  rw [ae,bf,sub_self,sub_self,norm_zero,add_zero] at q
  have nz := abs_pos.mpr (sub_ne_zero.mpr diff)
  have base : inner ℂ f (H e) = 0 := by
    apply norm_eq_zero.mp
    exact le_antisymm (nonpos_of_mul_nonpos_right q nz) (norm_nonneg _)
  refine ⟨base,?_⟩
  change v K e = (a:ℂ) • v H e at ae
  have c := congrArg (inner ℂ f) ae
  simpa only [v,away_apply,inner_sub_right,inner_smul_right,orth,mul_zero,sub_zero,base] using c

/-- A bound expressed entirely in the ideal short-time loss coefficients. -/
def test (H K : V → V) (e : V) (a : ℝ) :=
  score a (‖v H e‖^2) (‖v K e‖^2) (‖v H e + v K e‖^2)

theorem observed (H K : V → V) {e f : V} (he : ‖e‖ = 1) (hf : ‖f‖ = 1)
    (orth : inner ℂ f e = 0)
    (hH : inner ℂ (H f) e = inner ℂ f (H e))
    (hK : inner ℂ (K f) e = inner ℂ f (K e))
    (a b : ℝ) :
    |a-b| * ‖inner ℂ f (H e)‖ ≤ √(test H K e a) + √(test H K f b) := by
  rw [test,test,residual,residual,Real.sqrt_sq (norm_nonneg _),Real.sqrt_sq (norm_nonneg _)]
  exact cross H K he hf orth hH hK a b

end Ports

end
end Tangent352
#print axioms Tangent352.residual
#print axioms Tangent352.positive
#print axioms Tangent352.exact_test
#print axioms Tangent352.score_error
#print axioms Tangent352.robust
#print axioms Tangent352.fit_eq
#print axioms Tangent352.recover
#print axioms Tangent352.fitted
#print axioms Tangent352.saturation
#print axioms Tangent352.root_error
#print axioms Tangent352.fit_error
#print axioms Tangent352.leading
#print axioms Tangent352.one_step
#print axioms Tangent352.two_steps
#print axioms Tangent352.away_apply
#print axioms Tangent352.blank
#print axioms Tangent352.loss
#print axioms Tangent352.phase
#print axioms Tangent352.sequential
#print axioms Tangent352.single
#print axioms Tangent352.cross
#print axioms Tangent352.distinct
#print axioms Tangent352.observed
