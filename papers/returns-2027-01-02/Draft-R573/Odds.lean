import Mathlib

/-!
A bounded-scale reading. The kernel is an arbitrary continuous function of
log exposure bounded by one. The calculation uses the full real line.
-/
open Filter MeasureTheory Real
open scoped Topology
noncomputable section
namespace Odds

def p (x : ℝ) := (exp x)^2 / (1+(exp x)^2)
def score (x : ℝ) := 1-2*p x
def w (x : ℝ) := 2*exp x/(1+(exp x)^2)
def angle (x : ℝ) := 2*arctan (exp x)

theorem p_range (x : ℝ) : 0 < p x ∧ p x < 1 := by
  unfold p
  exact ⟨by positivity, (div_lt_one (by positivity)).2 (by linarith)⟩

theorem odds (x : ℝ) : p x / (1-p x) = exp x ^ 2 := by
  have h := (p_range x).2
  apply (div_eq_iff (show (1-p x) ≠ 0 by linarith)).2
  unfold p
  field_simp
  ring

theorem score_bound (x : ℝ) : ‖score x‖ ≤ 1 := by
  rw [Real.norm_eq_abs,abs_le]
  unfold score
  constructor <;> linarith [(p_range x).1,(p_range x).2]

theorem w_deriv (x : ℝ) : HasDerivAt w (w x * score x) x := by
  have h := ((Real.hasDerivAt_exp x).const_mul 2).div
    (((Real.hasDerivAt_exp x).pow 2).const_add 1) (by dsimp; positivity)
  convert h using 1
  · rfl
  unfold w score p
  dsimp
  field_simp


theorem angle_deriv (x : ℝ) : HasDerivAt angle (w x) x := by
  convert (((Real.hasDerivAt_arctan (exp x)).comp x (Real.hasDerivAt_exp x)).const_mul 2) using 1
  · rfl
  unfold w

  ring

theorem w_continuous : Continuous w := continuous_iff_continuousAt.mpr
  (fun x => (w_deriv x).continuousAt)

theorem w_int : Integrable w := by
  refine integrable_of_intervalIntegral_norm_bounded (2*π)
    (fun _ => w_continuous.integrableOn_Icc.mono_set Set.Ioc_subset_Icc_self)
    tendsto_neg_atTop_atBot (tendsto_id : Tendsto (fun x : ℝ => x) atTop atTop) ?_
  filter_upwards with z
  have hw : (fun x => ‖w x‖) = w := by
    funext x
    rw [Real.norm_eq_abs, abs_of_pos (by unfold w; positivity)]
  rw [hw,intervalIntegral.integral_eq_sub_of_hasDerivAt (fun x _ => angle_deriv x)
    (w_continuous.intervalIntegrable _ _)]
  unfold angle
  dsimp
  linarith [arctan_lt_pi_div_two (exp z), neg_pi_div_two_lt_arctan (exp (-z))]

theorem normalization : (∫ x, w x) = π := by
  have htop : Tendsto angle atTop (𝓝 (2*(π/2))) :=
    (tendsto_nhds_of_tendsto_nhdsWithin Real.tendsto_arctan_atTop |>.comp
      Real.tendsto_exp_atTop).const_mul 2
  have hbot : Tendsto angle atBot (𝓝 (2*arctan 0)) :=
    (Real.continuous_arctan.continuousAt.tendsto.comp Real.tendsto_exp_atBot).const_mul 2
  rw [integral_of_hasDerivAt_of_tendsto angle_deriv w_int hbot htop,arctan_zero]
  ring

def window (f : ℝ → ℝ) (a b k x : ℝ) : ℝ :=
  ∫ t in a+k*x..b+k*x, f t

theorem window_deriv {f : ℝ → ℝ} (hf : Continuous f) (a b k x : ℝ) :
    HasDerivAt (window f a b k) (k*(f (b+k*x) - f (a+k*x))) x := by
  let F := fun y => ∫ t in (0:ℝ)..y, f t
  have hF (y : ℝ) : HasDerivAt F (f y) y :=
    intervalIntegral.integral_hasDerivAt_right (hf.intervalIntegrable _ _)
      hf.aestronglyMeasurable.stronglyMeasurableAtFilter hf.continuousAt
  have hp (c : ℝ) : HasDerivAt (fun u => F (c+k*u)) (f (c+k*x)*k) x := by
    have h := (hF (c+k*x)).comp x (((hasDerivAt_id' x).const_mul k).const_add c)
    simpa [Function.comp_def] using h
  have hw : window f a b k = fun u => F (b+k*u) - F (a+k*u) := by
    funext u
    unfold F window
    linarith [intervalIntegral.integral_add_adjacent_intervals
      (hf.intervalIntegrable (μ := volume) 0 (a+k*u)) (hf.intervalIntegrable (a+k*u) (b+k*u))]
  rw [hw]
  convert (hp b).sub (hp a) using 1
  ring

theorem window_norm {f : ℝ → ℝ} (hb : ∀ x, ‖f x‖ ≤ 1) (a b k x : ℝ) :
    ‖window f a b k x‖ ≤ |b-a| := by
  unfold window
  simpa [add_sub_add_right_eq_sub] using
    (intervalIntegral.norm_integral_le_of_norm_le_const (a := a+k*x) (b := b+k*x)
    (f := f) (C := 1) (fun z _ => hb z))

def read (f : ℝ → ℝ) (a k : ℝ) : ℝ := ∫ x, w x * f (a+k*x)

theorem response_int {f : ℝ → ℝ} (hf : Continuous f) (hb : ∀ x, ‖f x‖ ≤ 1)
    (a k : ℝ) : Integrable (fun x => w x * f (a+k*x)) := by
  exact w_int.mul_bdd (hf.comp (show Continuous (fun x => a+k*x) by fun_prop)).aestronglyMeasurable
    (Filter.Eventually.of_forall (fun x => hb (a+k*x)))

theorem matched_record {f : ℝ → ℝ} (hf : Continuous f) (hb : ∀ x, ‖f x‖ ≤ 1)
    (a b k : ℝ) :
    (∫ x, w x * score x * window f a b k x) = k * (read f a k - read f b k) := by
  let V := window f a b k
  let D := fun x => k*(f (b+k*x) - f (a+k*x))
  have hw : Integrable (fun x => w x * score x) := by
    have hc : Continuous score := by unfold score p; fun_prop (disch := intro x; positivity)
    exact w_int.mul_bdd hc.aestronglyMeasurable (Filter.Eventually.of_forall score_bound)
  have hv : Continuous V :=
    continuous_iff_continuousAt.mpr fun x => (window_deriv hf a b k x).continuousAt
  have hi : Integrable (w * D) := by
    have hc : Continuous D := by unfold D; fun_prop
    apply w_int.mul_bdd (c := ‖k‖*(1+1)) hc.aestronglyMeasurable
    refine Filter.Eventually.of_forall fun x => ?_
    unfold D
    rw [norm_mul]
    exact mul_le_mul_of_nonneg_left ((norm_sub_le _ _).trans
      (add_le_add (hb _) (hb _))) (norm_nonneg _)
  have step := MeasureTheory.integral_mul_deriv_eq_deriv_mul_of_integrable
    (u := w) (v := V) (u' := fun x => w x * score x) (v' := D)
    (fun x _ => w_deriv x) (fun x _ => window_deriv hf a b k x) hi
    (hw.mul_bdd hv.aestronglyMeasurable (Filter.Eventually.of_forall (window_norm hb a b k)))
    (w_int.mul_bdd hv.aestronglyMeasurable (Filter.Eventually.of_forall (window_norm hb a b k)))
  have hleft : (∫ x, w x * D x) = k * (read f b k - read f a k) := by
    unfold read
    rw [← integral_sub (response_int hf hb b k) (response_int hf hb a k),
      ← integral_const_mul]
    refine integral_congr_ae (Filter.Eventually.of_forall fun x => ?_)
    unfold D
    ring
  rw [hleft] at step
  change (∫ x, w x * score x * V x) = _
  linarith

theorem score_integrates_to_zero : (∫ x, w x * score x) = 0 := by
  have hc : Continuous score := by unfold score p; fun_prop (disch := intro x; positivity)
  exact integral_eq_zero_of_hasDerivAt_of_integrable w_deriv
    (w_int.mul_bdd hc.aestronglyMeasurable (Filter.Eventually.of_forall score_bound)) w_int

theorem normalized_identity {f : ℝ → ℝ} (hf : Continuous f) (hb : ∀ x, ‖f x‖ ≤ 1)
    (a b k : ℝ) (hab : a < b) :
    (b-a) * ((∫ x, w x * score x * window f a b k x) / (π*(b-a))) =
      k * (read f a k / π - read f b k / π) := by
  rw [matched_record hf hb]
  have h : 0 < b-a := by linarith
  field_simp

theorem scale_dimension (d k : ℝ) (hd : 0 < d) (h : k*d = 2*(d-2)) :
    k < 2 ∧ d = 4/(2-k) := by
  have hh : k < 2 := by
    apply (mul_lt_mul_iff_left₀ hd).mp
    linarith
  refine ⟨hh, (eq_div_iff (by linarith : 2-k ≠ 0)).mpr ?_⟩
  linarith

theorem four_condition (d : ℝ) : d = 2*(d-2) ↔ d = 4 := by
  constructor <;> intro h <;> linarith

theorem fisher_length (x : ℝ) :
    (2 * p x * (1-p x))^2 / (p x * (1-p x)) = (w x)^2 := by
  have hp : 0 < p x := (p_range x).1
  have hq : 0 < 1-p x := sub_pos.mpr (p_range x).2
  have h : w x ^ 2 = 4*p x*(1-p x) := by
    unfold p w
    field_simp
    ring
  rw [h]
  field_simp
  norm_num

theorem p_deriv (x : ℝ) :
    HasDerivAt p (2 * p x * (1-p x)) x := by
  have h := ((Real.hasDerivAt_exp x).pow 2).div
    (((Real.hasDerivAt_exp x).pow 2).const_add 1) (by dsimp; positivity)
  convert h using 1
  · rfl
  unfold p
  dsimp
  field_simp

theorem two_bit_calibration (β δ c : ℝ) (hc : 0 < c)
    (h : β*(1-c) = δ*c) : δ = β*(1-c)/c := by
  apply (eq_div_iff hc.ne').2
  exact h.symm

theorem split_test (x y : ℝ) (hx : 0 < x) (hy : 0 < y)
    (h : (x-y)/(x+y) = -(1:ℝ)/3) : y = 2*x := by
  have he := (div_eq_iff (show x+y ≠ 0 by positivity)).mp h
  linarith

theorem echo_gap (u v q : ℝ) :
    (q*u^2 + (1-q)*v^2) - (q*u + (1-q)*v)^2 = q*(1-q)*(u-v)^2 := by ring

theorem different_shapes (u v q : ℝ) (hn : u ≠ v) (hl : 0 < q) (hr : q < 1) :
    (q*u + (1-q)*v)^2 < q*u^2 + (1-q)*v^2 := by
  have h := mul_pos (mul_pos hl (sub_pos.mpr hr)) (sq_pos_of_ne_zero (sub_ne_zero.mpr hn))
  linarith only [h, echo_gap u v q]

theorem ratio_test (m s e f k : ℝ) (he : 0 ≤ e) (hk : 0 ≤ k)
    (hm : e < m) (a b : ℝ) (ha : |m-a| ≤ e) (hb : |s-b| ≤ f) (h : k*a=b) :
    (s-f)/(m+e) ≤ k ∧ k ≤ (s+f)/(m-e) := by
  obtain ⟨ha1, ha2⟩ := abs_le.mp ha
  obtain ⟨hb1, hb2⟩ := abs_le.mp hb
  constructor
  · apply (div_le_iff₀ (by linarith : 0 < m+e)).2
    nlinarith
  · apply (le_div_iff₀ (by linarith : 0 < m-e)).2
    nlinarith

end Odds
#print axioms Odds.p_range
#print axioms Odds.odds
#print axioms Odds.score_bound
#print axioms Odds.w_deriv
#print axioms Odds.angle_deriv
#print axioms Odds.w_continuous
#print axioms Odds.w_int
#print axioms Odds.normalization
#print axioms Odds.window_deriv
#print axioms Odds.window_norm
#print axioms Odds.response_int
#print axioms Odds.matched_record
#print axioms Odds.score_integrates_to_zero
#print axioms Odds.normalized_identity
#print axioms Odds.scale_dimension
#print axioms Odds.four_condition
#print axioms Odds.fisher_length
#print axioms Odds.p_deriv
#print axioms Odds.two_bit_calibration
#print axioms Odds.split_test
#print axioms Odds.echo_gap
#print axioms Odds.different_shapes
#print axioms Odds.ratio_test

/- Paired controls with arbitrary scale sampling. -/
open Filter MeasureTheory Real
open scoped Topology
noncomputable section
namespace Sweep
open Odds

def g (x : ℝ) := 1 / (1 + (exp x)^2)
def primitive (x : ℝ) := x - log (1 + exp (2*x))/2

theorem integral_exists (a b : ℝ) :
    Integrable (fun x => g (x+a) - g (x+b)) := by
  have eq : (fun x => g (x+a) - g (x+b)) =
      (fun x => ((exp b^2-exp a^2)/(4*exp a*exp b)) * (w (x+a)*w (x+b))) := by
    ext x
    unfold g w
    rw [exp_add,exp_add]
    field_simp
    ring
  rw [eq]
  have hb : ∀ x : ℝ, ‖w (x+b)‖ ≤ 1 := by
    intro x
    rw [Real.norm_eq_abs, abs_of_pos (by unfold w; positivity)]
    unfold w
    apply (div_le_iff₀ (by positivity : (0:ℝ)<1+exp (x+b)^2)).2
    nlinarith [sq_nonneg (exp (x+b)-1)]
  exact ((w_int.comp_add_right a).mul_bdd
    ((w_continuous.comp (continuous_id.add continuous_const)).aestronglyMeasurable)
    (Eventually.of_forall hb)).const_mul _

theorem primitive_deriv (a x : ℝ) :
    HasDerivAt (fun t => primitive (t+a)) (g (x+a)) x := by
  have h := (hasDerivAt_id' x).add_const a
  have t := h.sub (((((h.const_mul 2).exp).const_add 1).log (by dsimp; positivity)).div_const 2)
  convert t using 1
  · rfl
  unfold g
  rw [two_mul (x+a),exp_add (x+a) (x+a)]
  field_simp
  ring

theorem reverse_primitive (x : ℝ) : primitive x = -log (1+exp (2*(-x)))/2 := by
  have e : 1 + exp (2*x) = exp (2*x)*(1+exp (2*(-x))) := by
    rw [mul_neg,exp_neg]
    field_simp
    ring
  unfold primitive
  rw [e, log_mul (by positivity) (by positivity), log_exp]
  ring

theorem primitive_top (a : ℝ) : Tendsto (fun x => primitive (x+a)) atTop (𝓝 0) := by
  have he : Tendsto (fun x : ℝ => 2*(-(x+a))) atTop atBot :=
    (tendsto_neg_atTop_atBot.comp (tendsto_atTop_add_const_right _ a tendsto_id)).const_mul_atBot (by norm_num)
  have h := (((tendsto_exp_atBot.comp he).const_add 1).log
    (by norm_num : (1:ℝ)+0 ≠ 0)).neg.div_const 2
  simp only [add_zero,log_one,neg_zero,zero_div] at h
  simpa only [reverse_primitive,Function.comp_apply] using h

theorem translate (a b : ℝ) :
    (∫ x, g (x+a) - g (x+b)) = b-a := by
  have bot (u : ℝ) : Tendsto (fun x => log (1+exp (2*(x+u)))/2) atBot (𝓝 0) := by
    have hu : Tendsto (fun x : ℝ => 2*(x+u)) atBot atBot :=
      (tendsto_atBot_add_const_right _ u tendsto_id).const_mul_atBot (by norm_num)
    have h := (((tendsto_exp_atBot.comp hu).const_add 1).log
      (by norm_num : (1:ℝ)+0 ≠ 0)).div_const 2
    simpa using h
  have lo : Tendsto (fun x => primitive (x+a) - primitive (x+b)) atBot (𝓝 (a-b)) := by
    have t := ((bot b).sub (bot a)).const_add (a-b)
    simp only [sub_zero,add_zero] at t
    refine t.congr' ?_
    filter_upwards with x
    unfold primitive
    ring
  have hi := (primitive_top a).sub (primitive_top b)
  rw [integral_of_hasDerivAt_of_tendsto (fun x =>
    (primitive_deriv a x).sub (primitive_deriv b x)) (integral_exists a b) lo hi]
  ring

theorem paired (x y k c : ℝ) :
    (∫ u, g (u+(c+k*x)) - g (u+(c+k*y))) =
      k * (∫ u, g (u+x) - g (u+y)) := by
  rw [translate, translate]
  ring

theorem finite_population {ι : Type} (s : Finset ι) (x weight : ι → ℝ) (k c : ℝ) :
    (∑ i ∈ s, ∑ j ∈ s, weight i * weight j * (p (x j) - p (x i)) *
      (∫ u, g (u+(c+k*x i)) - g (u+(c+k*x j)))) =
    k * (∑ i ∈ s, ∑ j ∈ s, weight i * weight j * (p (x j) - p (x i)) *
      (∫ u, g (u+x i) - g (u+x j))) := by
  simp_rw [paired, Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  ring
theorem with_drift (x y k a b : ℝ) :
    (∫ u, g (u+(a+k*x)) - g (u+(b+k*y))) =
      k * (∫ u, g (u+x) - g (u+y)) + (b-a) := by
  rw [translate, translate]
  ring

theorem design {ι : Type} (s : Finset ι) (x y w c : ι → ℝ) (k : ℝ) :
    (∑ i ∈ s, w i *
      (∫ u, g (u+(c i+k*x i)) - g (u+(c i+k*y i)))) =
    k * (∑ i ∈ s, w i * (∫ u, g (u+x i) - g (u+y i))) := by
  simp_rw [paired, Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  ring

end Sweep
#print axioms Sweep.with_drift
#print axioms Sweep.design
#print axioms Sweep.integral_exists
#print axioms Sweep.primitive_deriv
#print axioms Sweep.reverse_primitive
#print axioms Sweep.primitive_top
#print axioms Sweep.translate
#print axioms Sweep.paired
#print axioms Sweep.finite_population

/- Two conditionally independent comparisons, and a third scale to remove a floor. -/
namespace Race

def gap (p q : ℝ) := q^2*(1-p) - (1-q)^2*p

theorem conditioned_balance (p q : ℝ) (hp : p < 1) (hq : q < 1) :
    gap p q = 0 ↔ (q/(1-q))^2 = p/(1-p) := by
  rw [div_pow,div_eq_div_iff (pow_ne_zero 2 (sub_pos.mpr hq).ne')
    (sub_pos.mpr hp).ne']
  unfold gap
  rw [sub_eq_zero,mul_comm ((1-q)^2)]

theorem factor (r t : ℝ) (hr : 0 < r) (ht : 0 < t) :
    (2*(r/(1+r))-1)*gap (r/(1+r)) (t/(1+t)) =
    (r-1)*(t^2-r)/((1+r)^2*(1+t)^2) := by
  unfold gap
  field_simp
  ring

theorem exponent_sign (s t : ℝ) (hs : 0 < s) (ht : 0 < t) :
    (s^2*t-1)*(t^2-s^2*t)/((1+s^2*t)^2*(1+t)^2) =
      (s^2*t-1)*t*(t-s^2)/((1+s^2*t)^2*(1+t)^2) := by
  have h : 0 < (1+s^2*t)^2*(1+t)^2 := by positivity
  field_simp

theorem dimension_balance (s : ℝ) (d : ℕ) (hs : 0 < s) (hne : s ≠ 1) (hd : 2 ≤ d) :
    (s^(d-2))^2 = s^d ↔ d = 4 := by
  rw [← pow_mul]
  constructor
  · intro h
    have he : (d-2)*2=d := (pow_right_injective₀ hs hne) h
    omega
  · intro h
    subst d
    rfl

theorem same_pair (a b : ℝ) : a*a+b*b-(a*b+b*a)=(a-b)^2 := by ring

theorem no_cancellation {ι : Type} (s : Finset ι) (w f : ι → ℝ)
    (hw : ∀ i ∈ s, 0 < w i) :
    (∑ i ∈ s, w i * (f i)^2) = 0 ↔ ∀ i ∈ s, f i = 0 := by
  rw [Finset.sum_eq_zero_iff_of_nonneg (fun i hi =>
    mul_nonneg (hw i hi).le (sq_nonneg _))]
  exact forall_congr' fun i => forall_congr' fun hi => by
    simp [(hw i hi).ne']

theorem remove_floor (a b c t : ℝ) (hab : a+b ≠ 0) (hbc : b+c ≠ 0) (h : a-b=t*(b-c)) :
    (2*(a/(a+b))-1)*(b/(b+c)) =
      t*((1-a/(a+b))*(2*(b/(b+c))-1)) := by
  field_simp
  linear_combination b*h

theorem floor_statistic (u v r t : ℝ) (hr : 0 < r) (hu : u=t*v) :
    (2*(r/(1+r))-1)*(u^2*(1-r/(1+r))-v^2*(r/(1+r))) =
    (r-1)*(t^2-r)*v^2/(1+r)^2 := by
  rw [hu]
  field_simp
  ring

end Race
#print axioms Race.conditioned_balance
#print axioms Race.factor
#print axioms Race.exponent_sign
#print axioms Race.dimension_balance
#print axioms Race.same_pair
#print axioms Race.no_cancellation
#print axioms Race.remove_floor
#print axioms Race.floor_statistic

namespace Gate

theorem directed (r t a : ℝ) (hr : 0 < r) :
    (2*(r/(1+r))-1)*((1-r/(1+r))*(t*a)^2-(r/(1+r))*a^2) =
      a^2*(r-1)*(t^2-r)/(1+r)^2 := by
  field_simp
  ring

theorem separate_hits (w a r t : ℝ) :
    (r*w-w)*(w*(t*a)^2-r*w*a^2) = (w*a)^2*(r-1)*(t^2-r) := by ring

theorem equal_signs (p u v : ℝ) (h : (1-p)*u^2=p*v^2) :
    p*((1-p)*u^2)+(1-p)*(p*v^2) =
    (1-p)*((1-p)*u^2)+p*(p*v^2) := by
  rw [h]
  ring

end Gate
#print axioms Gate.directed
#print axioms Gate.separate_hits
#print axioms Gate.equal_signs
