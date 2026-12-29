import Mathlib.Analysis.InnerProductSpace.Symmetric
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.MeasureTheory.Integral.Prod
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

open scoped InnerProductSpace ComplexConjugate

/-! R396. Algebra in the variation-of-constants estimate of Return §4.
The signs act on an arbitrary complex inner product space. -/
namespace Contact396

theorem moveSign {R : Type*} [Ring R] {U V : R}
    (hU : U * U = 1) (hV : V * V = 1) :
    (U - V) * V = -U * (U - V) := by
  rw [sub_mul, neg_mul, mul_sub, hU, hV, neg_sub]

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
variable {U V : Module.End ℂ E}

theorem signInner (hU : U * U = 1) (h : U.IsSymmetric) (v w : E) :
    ⟪U v, U w⟫_ℂ = ⟪v, w⟫_ℂ := by
  rw [h, ← mul_apply_eq_comp, hU, one_apply_eq_self]

theorem rotationInner (hU : U * U = 1) (h : U.IsSymmetric)
    (c s : ℝ) (hc : c ^ 2 + s ^ 2 = 1) (v w : E) :
    ⟪(c : ℂ) • v + (Complex.I * s) • U v,
     (c : ℂ) • w + (Complex.I * s) • U w⟫_ℂ = ⟪v, w⟫_ℂ := by
  have hcs : (c : ℂ)^2 + (s : ℂ)^2 = 1 := by
    exact_mod_cast hc
  rw [inner_add_left, inner_add_right, inner_add_right]
  simp only [inner_smul_left, inner_smul_right, map_mul, Complex.conj_ofReal,
    Complex.conj_I, signInner hU h, h v w]
  calc
    _ = ((c : ℂ)^2 - Complex.I^2 * (s : ℂ)^2) * ⟪v, w⟫_ℂ := by ring
    _ = _ := by rw [Complex.I_sq, neg_one_mul, sub_neg_eq_add, hcs, one_mul]

theorem rotationNorm (hU : U * U = 1) (h : U.IsSymmetric)
    (c s : ℝ) (hc : c ^ 2 + s ^ 2 = 1) (v : E) :
    ‖(c : ℂ) • v + (Complex.I * s) • U v‖ = ‖v‖ := by
  apply (sq_eq_sq₀ (norm_nonneg _) (norm_nonneg _)).mp
  rw [@norm_sq_eq_re_inner ℂ, rotationInner hU h c s hc, norm_sq_eq_re_inner (𝕜 := ℂ)]

theorem moveRotation (hU : U * U = 1) (hV : V * V = 1)
    (c s : ℝ) (x : E) :
    (U - V) ((c : ℂ) • x - (Complex.I * s) • V x)
    = (c : ℂ) • (U - V) x + (Complex.I * s) • U ((U - V) x) := by
  rw [map_sub, map_smul, map_smul, ← mul_apply_eq_comp, moveSign hU hV,
    mul_apply_eq_comp, LinearMap.neg_apply, smul_neg, sub_neg_eq_add]

theorem contactNorm (hU : U * U = 1) (hV : V * V = 1) (h : U.IsSymmetric)
    (c s : ℝ) (hc : c ^ 2 + s ^ 2 = 1) (x : E) :
    ‖(U - V) ((c : ℂ) • x - (Complex.I * s) • V x)‖ = ‖(U - V) x‖ := by
  rw [moveRotation hU hV, rotationNorm hU h c s hc]

theorem frozenNorm (hU : U * U = 1) (hV : V * V = 1) (h : U.IsSymmetric)
    (a : ℝ) (x : E) :
    ‖(U - V) ((Real.cos a : ℂ) • x - (Complex.I * Real.sin a) • V x)‖
      = ‖(U - V) x‖ :=
  contactNorm hU hV h _ _ (by rw [add_comm, Real.sin_sq_add_cos_sq]) x

open MeasureTheory

variable {α : Type*} [MeasurableSpace α] {μ : Measure α} [IsProbabilityMeasure μ]

theorem meanSquare (f : α → ℝ) (h1 : Integrable f μ)
    (h2 : Integrable (fun x => f x ^ 2) μ) :
    (∫ x, f x ∂μ)^2 ≤ ∫ x, f x ^ 2 ∂μ := by
  let m := ∫ x, f x ∂μ
  have h : (∫ x, (2 * m) * f x ∂μ) ≤ ∫ x, f x ^ 2 + m^2 ∂μ := by
    apply integral_mono (h1.const_mul (2*m)) (h2.add (integrable_const _))
    intro x
    change 2 * m * f x ≤ f x ^ 2 + m^2
    linarith [sq_nonneg (f x - m)]
  rw [integral_const_mul, integral_add h2 (integrable_const _), integral_const] at h
  simp only [probReal_univ, one_smul] at h
  dsimp [m] at h
  linarith

omit [MeasurableSpace α] in
/-- The time-ordered integrand is extended by zero on the other half of the square. -/
theorem halfSquare [LinearOrder α] (W : α → Module.End ℂ E) (x : E) (v s : α) :
    (if s ≤ v then ‖(W s - W v) x‖ else 0) ^ 2
    + (if v ≤ s then ‖(W v - W s) x‖ else 0) ^ 2 = ‖(W s - W v) x‖ ^ 2 := by
  rcases lt_trichotomy s v with hv | hv | hv
  · simp [hv.le, not_le.mpr hv]
  · subst s
    simp
  · simp only [ite_eq_right (not_le.mpr hv), ite_eq_left hv.le, zero_pow (by decide : 2 ≠ 0),
      zero_add, LinearMap.sub_apply, norm_sub_rev (W v x) (W s x)]

/-- Integrating a variation-of-constants bound over any probability space of times. -/
theorem integratedError (e : α → ℝ) (θ : ℝ) (f g : α → α → ℝ)
    (hn : ∀ v, 0 ≤ e v)
    (he : Integrable (fun v => e v ^ 2) μ)
    (hf : ∀ v, Integrable (f v) μ)
    (hf2 : ∀ v, Integrable (fun s => f v s ^ 2) μ)
    (hf2' : ∀ s, Integrable (fun v => f v s ^ 2) μ)
    (hj : Integrable (fun p : α × α => f p.1 p.2 ^ 2) (μ.prod μ))
    (pair : ∀ v s, f v s ^ 2 + f s v ^ 2 = g v s ^ 2)
    (localBound : ∀ v, e v ≤ θ * ∫ s, f v s ∂μ) :
    (∫ v, e v ^ 2 ∂μ) ≤ θ ^ 2 * ((∫ v, ∫ s, g v s ^ 2 ∂μ ∂μ) / 2) := by
  have swap : (∫ v, ∫ s, f v s ^ 2 ∂μ ∂μ) = ∫ s, ∫ v, f v s ^ 2 ∂μ ∂μ :=
    integral_integral_swap (f := fun v s => f v s ^ 2) hj
  have split : (∫ v, ∫ s, g v s ^ 2 ∂μ ∂μ) =
      (∫ v, ∫ s, f v s ^ 2 ∂μ ∂μ) + ∫ v, ∫ s, f s v ^ 2 ∂μ ∂μ := by
    rw [← integral_add hj.integral_prod_left hj.integral_prod_right]
    apply integral_congr_ae
    apply Filter.Eventually.of_forall
    intro v
    change (∫ s, g v s ^ 2 ∂μ) = (∫ s, f v s ^ 2 ∂μ) + ∫ s, f s v ^ 2 ∂μ
    rw [← integral_add (hf2 v) (hf2' v)]
    simp only [pair]
  rw [split, ← swap, add_self_div_two, ← integral_const_mul]
  apply integral_mono he (hj.integral_prod_left.const_mul _)
  intro v
  have hs := (sq_le_sq₀ (hn v) ((hn v).trans (localBound v))).mpr (localBound v)
  rw [mul_pow] at hs
  exact hs.trans (mul_le_mul_of_nonneg_left (meanSquare (f v) (hf v) (hf2 v)) (sq_nonneg θ))

/-- The integrand may include the frozen comparison rotation. The integral bound
and integrability are inputs. No discretization of the inspection time is used. -/
theorem comparison [LinearOrder α] (W : α → Module.End ℂ E) (x : E)
    (hW : ∀ s, W s * W s = 1) (hSym : ∀ s, (W s).IsSymmetric)
    (a e : α → ℝ) (θ : ℝ) (f : α → α → ℝ)
    (hfrozen : ∀ v s, f v s = if s ≤ v then
        ‖(W s - W v) ((Real.cos (a s) : ℂ) • x -
          (Complex.I * Real.sin (a s)) • W v x)‖ else 0)
    (hn : ∀ v, 0 ≤ e v)
    (he : Integrable (fun v => e v ^ 2) μ)
    (hf : ∀ v, Integrable (f v) μ)
    (hf2 : ∀ v, Integrable (fun s => f v s ^ 2) μ)
    (hf2' : ∀ s, Integrable (fun v => f v s ^ 2) μ)
    (hj : Integrable (fun p : α × α => f p.1 p.2 ^ 2) (μ.prod μ))
    (localBound : ∀ v, e v ≤ θ * ∫ s, f v s ∂μ) :
    (∫ v, e v ^ 2 ∂μ) ≤ θ ^ 2 * ((∫ v, ∫ s, ‖(W s - W v) x‖ ^ 2 ∂μ ∂μ) / 2) := by
  apply integratedError e θ f (fun v s => ‖(W s - W v) x‖)
    hn he hf hf2 hf2' hj _ localBound
  intro v s
  rw [hfrozen v s, hfrozen s v, frozenNorm (hW s) (hW v) (hSym s),
    frozenNorm (hW v) (hW s) (hSym v)]
  exact halfSquare W x v s

/-- Convert conditional sign errors into a bound at the actual polarization. -/
theorem undoSign (r z badPlus badMinus sqPlus sqMinus err : ℝ)
    (hr : 0 ≤ r) (hr' : r ≤ 1) (hp : 0 ≤ badPlus) (hm : 0 ≤ badMinus)
    (hplus : badPlus ≤ sqPlus) (hminus : badMinus ≤ sqMinus)
    (average : (sqPlus + sqMinus) / 2 = err ^ 2)
    (sign : z = (1+r)/2 * (1-2*badPlus) - (1-r)/2 * (1-2*badMinus)) :
    |r-z| ≤ 2*(1+r)*err^2 := by
  have plus := mul_le_mul_of_nonneg_left (hplus.trans (le_add_of_nonneg_right
    (hm.trans hminus))) (show 0 ≤ 1+r by linarith)
  have minus := mul_le_mul_of_nonneg_left (hminus.trans (le_add_of_nonneg_left
    (hp.trans hplus))) (show 0 ≤ 1+r by linarith)
  rw [← average]
  rw [abs_le]
  constructor
  · linarith [mul_nonneg (show 0 ≤ 1+r by linarith) hp, mul_nonneg hr hm]
  · linarith [mul_nonneg (sub_nonneg.mpr hr') hm]

end Contact396
#print axioms Contact396.moveSign
#print axioms Contact396.signInner
#print axioms Contact396.rotationInner
#print axioms Contact396.rotationNorm
#print axioms Contact396.moveRotation
#print axioms Contact396.contactNorm
#print axioms Contact396.frozenNorm
#print axioms Contact396.meanSquare
#print axioms Contact396.halfSquare
#print axioms Contact396.integratedError
#print axioms Contact396.comparison
#print axioms Contact396.undoSign
