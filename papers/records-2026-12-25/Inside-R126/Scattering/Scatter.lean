import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.Analysis.Complex.RealDeriv
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum

namespace Scatter
open Set Real intervalIntegral MeasureTheory ComplexConjugate
noncomputable section

/- Rotating amplitudes normalized at a. One scalar eigenchannel, real propagation
   coordinate. No WKB approximation or integration of rapid oscillations. -/

def budget (c : ℝ → ℂ) (a b : ℝ) : ℝ := ∫ t in a..b, ‖c t‖

structure Column (a b : ℝ) (c u v : ℝ → ℂ) : Prop where
  order : a ≤ b
  regular : ContinuousOn c (Icc a b)
  left : u a = 1
  right : v a = 0
  forward : ∀ t ∈ Icc a b, HasDerivAt u (c t * v t) t
  backward : ∀ t ∈ Icc a b, HasDerivAt v (conj (c t) * u t) t

variable {a b : ℝ} {c u v : ℝ → ℂ}

theorem conj_deriv {t : ℝ} {d : ℂ} (h : HasDerivAt u d t) :
    HasDerivAt (fun x => conj (u x)) (conj d) t :=
  Complex.conjCLE.toContinuousLinearMap.hasFDerivAt.comp_hasDerivAt t h

theorem flux_deriv (h : Column a b c u v) (t : ℝ) (ht : t ∈ Icc a b) :
    HasDerivAt (fun x => u x * conj (u x) - v x * conj (v x)) 0 t := by
  have f := h.forward t ht
  have g := h.backward t ht
  have d := (f.mul (conj_deriv f)).sub (g.mul (conj_deriv g))
  convert d using 1
  simp only [map_mul, starRingEnd_apply, star_star]
  ring

theorem flux (h : Column a b c u v) (t : ℝ) (ht : t ∈ Icc a b) :
    ‖u t‖^2 - ‖v t‖^2 = 1 := by
  have q : ∀ x ∈ uIcc a t, HasDerivAt
      (fun y => u y * conj (u y) - v y * conj (v y)) (0 : ℂ) x := by
    rw [uIcc_of_le ht.1]
    exact fun x hx => flux_deriv h x ⟨hx.1, hx.2.trans ht.2⟩
  have d := integral_eq_sub_of_hasDerivAt (f' := fun _ => (0:ℂ)) q
    (continuous_const.intervalIntegrable a t)
  simp only [intervalIntegral.integral_zero, h.left, h.right, map_one, map_zero,
    mul_one, mul_zero, sub_zero, Complex.mul_conj, Complex.normSq_eq_norm_sq] at d
  have e := sub_eq_zero.mp d.symm
  exact_mod_cast e

theorem continuous_f (h : Column a b c u v) : ContinuousOn u (Icc a b) :=
  fun x hx => (h.forward x hx).continuousAt.continuousWithinAt

theorem continuous_b (h : Column a b c u v) : ContinuousOn v (Icc a b) :=
  fun x hx => (h.backward x hx).continuousAt.continuousWithinAt

theorem budget_nn (hab : a ≤ b) (g : ℝ → ℂ) : 0 ≤ budget g a b :=
  intervalIntegral.integral_nonneg hab fun _ _ => norm_nonneg _

theorem budget_conj (g : ℝ → ℂ) (l r : ℝ) :
    budget (fun t => conj (g t)) l r = budget g l r := by
  simp only [budget,Complex.norm_conj]

theorem step (hc : ContinuousOn c (Icc a b)) (hv : ContinuousOn v (Icc a b))
    (du : ∀ t ∈ Icc a b, HasDerivAt u (c t * v t) t)
    {M : ℝ} (bound : ∀ t ∈ Icc a b, ‖v t‖ ≤ M) {t : ℝ} (ht : t ∈ Icc a b) :
    ‖u t - u a‖ ≤ M * budget c a b := by
  have sub : uIcc a t ⊆ Icc a b := by
    rw [uIcc_of_le ht.1]
    exact fun _ hx => ⟨hx.1,hx.2.trans ht.2⟩
  have cv : IntervalIntegrable (fun x => c x * v x) volume a t :=
    ((hc.mul hv).mono sub).intervalIntegrable
  have eq := integral_eq_sub_of_hasDerivAt (fun x hx => du x (sub hx)) cv
  have ci : IntervalIntegrable (fun x => ‖c x‖) volume a b := by
    apply ContinuousOn.intervalIntegrable
    rw [uIcc_of_le (ht.1.trans ht.2)]
    exact hc.norm
  have cm : IntervalIntegrable (fun x => M * ‖c x‖) volume a t :=
    (continuousOn_const.mul (hc.norm.mono sub)).intervalIntegrable
  have pos := (norm_nonneg _).trans (bound t ht)
  calc
    _ = ‖∫ x in a..t, c x * v x‖ := by rw [eq]
    _ ≤ ∫ x in a..t, ‖c x * v x‖ := norm_integral_le_integral_norm ht.1
    _ ≤ ∫ x in a..t, M * ‖c x‖ := by
      apply integral_mono_on ht.1 cv.norm cm
      intro x hx
      rw [norm_mul, mul_comm]
      exact mul_le_mul_of_nonneg_right (bound x ⟨hx.1,hx.2.trans ht.2⟩) (norm_nonneg _)
    _ ≤ M * budget c a b := by
      rw [intervalIntegral.integral_const_mul]
      exact mul_le_mul_of_nonneg_left (integral_mono_interval le_rfl ht.1 ht.2
        (Filter.Eventually.of_forall fun _ => norm_nonneg _) ci) pos


theorem unit_lower (h : Column a b c u v) {t : ℝ} (ht : t ∈ Icc a b) :
    1 ≤ ‖u t‖ := by
  nlinarith only [flux h t ht, norm_nonneg (u t), sq_nonneg ‖v t‖]

theorem back_bound (h : Column a b c u v) {η : ℝ}
    (hb : budget c a b ≤ η) (he : η < 1)
    (t : ℝ) (ht : t ∈ Icc a b) : ‖v t‖ ≤ η / √(1-η^2) := by
  obtain ⟨s, hs, hsmax⟩ := isCompact_Icc.exists_isMaxOn (nonempty_Icc.mpr h.order)
    (continuous_f h).norm
  have n := (budget_nn h.order c).trans hb
  have ht' : 0 < 1-η^2 := by nlinarith
  have aux (x : ℝ) (hx : x ∈ Icc a b) : ‖v x‖ ≤ ‖u s‖ * η := by
    have w := step h.regular.conj (continuous_f h) h.backward
      (fun _ ha => hsmax ha) hx
    rw [h.right, sub_zero, budget_conj] at w
    exact w.trans (mul_le_mul_of_nonneg_left hb (norm_nonneg _))
  have q : ‖u s‖ * √(1-η^2) ≤ 1 := by
    apply le_of_sq_le_sq _ zero_le_one
    rw [mul_pow,Real.sq_sqrt ht'.le]
    linarith only [flux h s hs, pow_le_pow_left₀ (norm_nonneg _) (aux s hs) 2]
  apply (aux t ht).trans
  rw [le_div_iff₀ (Real.sqrt_pos.mpr ht'),mul_right_comm]
  exact mul_le_of_le_one_left n q

theorem front_bound (h : Column a b c u v) {η : ℝ}
    (hb : budget c a b ≤ η) (he : η < 1)
    (t : ℝ) (ht : t ∈ Icc a b) : ‖u t - 1‖ ≤ η^2 / √(1-η^2) := by
  have w := step h.regular (continuous_b h) h.forward (back_bound h hb he) ht
  rw [h.left] at w
  have n := (budget_nn h.order c).trans hb
  calc
    _ ≤ _ := w
    _ ≤ η / √(1-η^2) * η := mul_le_mul_of_nonneg_left hb (by positivity)
    _ = _ := by ring

def transmit (U : ℂ) : ℂ := (conj U)⁻¹
def reflect (U V : ℂ) : ℂ := -V / conj U

theorem input_output {U V : ℂ} (f : ‖U‖^2 - ‖V‖^2 = 1) :
    U + conj V * reflect U V = transmit U ∧
    V + conj U * reflect U V = 0 := by
  have ul : 1 ≤ ‖U‖ := by nlinarith [norm_nonneg U, sq_nonneg ‖V‖]
  have hn : conj U ≠ 0 := by
    apply norm_pos_iff.mp
    rw [Complex.norm_conj]
    linarith
  have d : U * conj U - V * conj V = 1 := by
    rw [Complex.mul_conj, Complex.mul_conj, Complex.normSq_eq_norm_sq,
      Complex.normSq_eq_norm_sq,← Complex.ofReal_sub,f,Complex.ofReal_one]
  unfold reflect transmit
  constructor
  · field_simp
    linear_combination d
  · field_simp
    ring

theorem conservation {U V : ℂ} (f : ‖U‖^2 - ‖V‖^2 = 1) :
    ‖transmit U‖^2 + ‖reflect U V‖^2 = 1 := by
  have ul : 1 ≤ ‖U‖ := by nlinarith [norm_nonneg U, sq_nonneg ‖V‖]
  have hn : 0 < ‖U‖ := lt_of_lt_of_le zero_lt_one ul
  unfold reflect transmit
  rw [norm_inv,norm_div, norm_neg, Complex.norm_conj]
  field_simp
  linarith

theorem reflection_bound (h : Column a b c u v) {η : ℝ}
    (hb : budget c a b ≤ η) (he : η < 1) : ‖reflect (u b) (v b)‖ ≤ η := by
  have e : b ∈ Icc a b := ⟨h.order,le_rfl⟩
  have n := (budget_nn h.order c).trans hb
  have ht : 0 < 1-η^2 := by nlinarith
  have l := (le_div_iff₀ (Real.sqrt_pos.mpr ht)).mp (back_bound h hb he b e)
  have d := pow_le_pow_left₀ (by positivity) l 2
  rw [mul_pow,Real.sq_sqrt ht.le] at d
  unfold reflect
  rw [norm_div, norm_neg, Complex.norm_conj,
    div_le_iff₀ (lt_of_lt_of_le zero_lt_one (unit_lower h e))]
  apply le_of_sq_le_sq _ (by positivity)
  linarith only [d, congrArg (fun x => η^2*x) (flux h b e)]

theorem transmission_bound (h : Column a b c u v) {η : ℝ}
    (hb : budget c a b ≤ η) (he : η < 1) :
    ‖transmit (u b) - 1‖ ≤ η^2 / √(1-η^2) := by
  have e : b ∈ Icc a b := ⟨h.order,le_rfl⟩
  have ul := unit_lower h e
  have hn : conj (u b) ≠ 0 := by
    apply norm_pos_iff.mp
    rw [Complex.norm_conj]
    linarith
  have ie : transmit (u b) - 1 = conj (1-u b) / conj (u b) := by
    rw [map_sub,map_one]
    unfold transmit
    field_simp
  rw [ie, norm_div,Complex.norm_conj,Complex.norm_conj,norm_sub_rev]
  exact (div_le_self (norm_nonneg _) ul).trans (front_bound h hb he b e)

/- Reduction from the second-order wave equation.
   The forward carrier is exp(-i θ), with θ' = k > 0. -/

def X (k : ℝ → ℝ) (p : ℝ → ℂ) (t : ℝ) : ℂ := (↑(√(k t)) : ℂ) * p t
def Y (k : ℝ → ℝ) (q : ℝ → ℂ) (t : ℝ) : ℂ := Complex.I * q t / ↑(√(k t))
def rot (s : ℝ) : ℂ := Complex.exp (↑s * Complex.I)
def rate (k dk : ℝ → ℝ) (t : ℝ) : ℝ := dk t / (2 * k t)
def twist (k dk θ : ℝ → ℝ) (t : ℝ) : ℂ := ↑(rate k dk t) * rot (θ t)^2
def F (k θ : ℝ → ℝ) (p q : ℝ → ℂ) (t : ℝ) : ℂ :=
  rot (θ t) * (X k p t + Y k q t) / 2
def B (k θ : ℝ → ℝ) (p q : ℝ → ℂ) (t : ℝ) : ℂ :=
  conj (rot (θ t)) * (X k p t - Y k q t) / 2

variable {k dk θ : ℝ → ℝ} {p q : ℝ → ℂ} {t : ℝ}

theorem deriv_X (hk : HasDerivAt k (dk t) t) (kp : 0 < k t)
    (hp : HasDerivAt p (q t) t) :
    HasDerivAt (X k p) (↑(rate k dk t) * X k p t - ↑(k t) * Complex.I * Y k q t) t := by
  have r : (↑(√(k t)) : ℂ) ≠ 0 :=
    Complex.ofReal_ne_zero.mpr (ne_of_gt (Real.sqrt_pos.mpr kp))
  have sq : (↑(√(k t)) : ℂ)^2 = ↑(k t) := by exact_mod_cast Real.sq_sqrt kp.le
  convert! ((hk.sqrt kp.ne').ofReal_comp.mul hp) using 1
  unfold X Y rate
  push_cast
  rw [← sq]
  field_simp
  ring_nf
  rw [Complex.I_sq]
  ring

theorem deriv_Y (hk : HasDerivAt k (dk t) t) (kp : 0 < k t)
    (hq : HasDerivAt q (-(↑(k t):ℂ)^2 * p t) t) :
    HasDerivAt (Y k q) (-(↑(rate k dk t) * Y k q t) - ↑(k t) * Complex.I * X k p t) t := by
  have r : (↑(√(k t)) : ℂ) ≠ 0 :=
    Complex.ofReal_ne_zero.mpr (ne_of_gt (Real.sqrt_pos.mpr kp))
  have sq : (↑(√(k t)) : ℂ)^2 = ↑(k t) := by exact_mod_cast Real.sq_sqrt kp.le
  convert! ((hq.const_mul Complex.I).fun_div (hk.sqrt kp.ne').ofReal_comp r) using 1
  unfold X Y rate
  push_cast
  rw [← sq]
  field_simp
  ring

theorem rot_unit (s : ℝ) : rot s * conj (rot s) = 1 := by
  rw [Complex.mul_conj,Complex.normSq_eq_norm_sq,rot,Complex.norm_exp_ofReal_mul_I]
  simp

theorem deriv_rot (hθ : HasDerivAt θ (k t) t) :
    HasDerivAt (fun x => rot (θ x)) (rot (θ t) * (↑(k t) * Complex.I)) t :=
  (hθ.ofReal_comp.mul_const Complex.I).cexp

theorem deriv_forward (hk : HasDerivAt k (dk t) t) (kp : 0 < k t)
    (hp : HasDerivAt p (q t) t) (hq : HasDerivAt q (-(↑(k t):ℂ)^2 * p t) t)
    (hθ : HasDerivAt θ (k t) t) :
    HasDerivAt (F k θ p q) (twist k dk θ t * B k θ p q t) t := by
  have d := ((deriv_rot hθ).mul ((deriv_X hk kp hp).add (deriv_Y hk kp hq))).div_const 2
  convert! d using 1
  unfold twist B
  simp only [Pi.add_apply]
  linear_combination ↑(rate k dk t) * rot (θ t) * (X k p t - Y k q t) / 2 *
    rot_unit (θ t)

theorem deriv_backward (hk : HasDerivAt k (dk t) t) (kp : 0 < k t)
    (hp : HasDerivAt p (q t) t) (hq : HasDerivAt q (-(↑(k t):ℂ)^2 * p t) t)
    (hθ : HasDerivAt θ (k t) t) :
    HasDerivAt (B k θ p q) (conj (twist k dk θ t) * F k θ p q t) t := by
  have d := ((conj_deriv (deriv_rot hθ)).mul
    ((deriv_X hk kp hp).sub (deriv_Y hk kp hq))).div_const 2
  convert! d using 1
  unfold twist F
  simp only [map_mul,map_pow,Complex.conj_ofReal,Complex.conj_I,Pi.sub_apply]
  linear_combination ↑(rate k dk t) * conj (rot (θ t)) * (X k p t + Y k q t) / 2 *
    rot_unit (θ t)

theorem budget_twist (g h r : ℝ → ℝ) (l e : ℝ) :
    budget (twist g h r) l e = ∫ t in l..e, |h t / (2 * g t)| := by
  simp only [budget, twist, rate, norm_mul, norm_pow, rot, Complex.norm_exp_ofReal_mul_I,
    one_pow,mul_one,Complex.norm_real,Real.norm_eq_abs]

structure Wave (a b : ℝ) (k dk θ : ℝ → ℝ) (p q : ℝ → ℂ) : Prop where
  order : a ≤ b
  positive : ∀ t ∈ Icc a b, 0 < k t
  smooth : ContinuousOn dk (Icc a b)
  deriv_k : ∀ t ∈ Icc a b, HasDerivAt k (dk t) t
  phase : ∀ t ∈ Icc a b, HasDerivAt θ (k t) t
  deriv_p : ∀ t ∈ Icc a b, HasDerivAt p (q t) t
  equation : ∀ t ∈ Icc a b, HasDerivAt q (-(↑(k t):ℂ)^2 * p t) t
  input_f : F k θ p q a = 1
  input_b : B k θ p q a = 0

theorem column_of_wave (w : Wave a b k dk θ p q) :
    Column a b (twist k dk θ) (F k θ p q) (B k θ p q) := by
  refine ⟨w.order, ?_, w.input_f, w.input_b, ?_, ?_⟩
  · have ck : ContinuousOn k (Icc a b) :=
      fun x hx => (w.deriv_k x hx).continuousAt.continuousWithinAt
    have cr : ContinuousOn (rate k dk) (Icc a b) :=
      w.smooth.div (continuousOn_const.mul ck)
        (fun x hx => mul_ne_zero two_ne_zero (w.positive x hx).ne')
    have cs : ContinuousOn (fun x => rot (θ x)) (Icc a b) :=
      fun x hx => (deriv_rot (w.phase x hx)).continuousAt.continuousWithinAt
    exact cr.ofReal.mul (cs.pow 2)
  · exact fun x hx => deriv_forward (w.deriv_k x hx) (w.positive x hx)
      (w.deriv_p x hx) (w.equation x hx) (w.phase x hx)
  · exact fun x hx => deriv_backward (w.deriv_k x hx) (w.positive x hx)
      (w.deriv_p x hx) (w.equation x hx) (w.phase x hx)

/- Build the scattering solution from the transfer column and its conjugate.
   Here P denotes the spatial wave and Q its derivative. -/
def mix (p : ℝ → ℂ) (r : ℂ) (t : ℝ) : ℂ := p t + conj (p t) * r

theorem mix_deriv (hp : HasDerivAt p (q t) t) (r : ℂ) :
    HasDerivAt (mix p r) (mix q r t) t :=
  hp.add ((conj_deriv hp).mul_const r)

theorem mix_equation (hq : HasDerivAt q (-(↑(k t):ℂ)^2 * p t) t) (r : ℂ) :
    HasDerivAt (mix q r) (-(↑(k t):ℂ)^2 * mix p r t) t := by
  convert! hq.add ((conj_deriv hq).mul_const r) using 1
  simp only [mix,map_mul,map_neg,map_pow,Complex.conj_ofReal]
  ring

theorem mix_F (g s : ℝ → ℝ) (x y : ℝ → ℂ) (r : ℂ) (z : ℝ) :
    F g s (mix x r) (mix y r) z = F g s x y z + conj (B g s x y z) * r := by
  simp only [F,B,X,Y,mix,map_mul,map_sub,map_div₀, Complex.conj_ofReal,Complex.conj_I,
      map_ofNat]
  simp only [starRingEnd_apply,star_star]
  ring

theorem mix_B (g s : ℝ → ℝ) (x y : ℝ → ℂ) (r : ℂ) (z : ℝ) :
    B g s (mix x r) (mix y r) z = B g s x y z + conj (F g s x y z) * r := by
  simp only [F,B,X,Y,mix,map_mul,map_add,map_div₀, Complex.conj_ofReal,Complex.conj_I,
      map_ofNat]
  ring

theorem flux_endpoint (w : Wave a b k dk θ p q) :
    ‖F k θ p q b‖^2 - ‖B k θ p q b‖^2 = 1 :=
  flux (column_of_wave w) b ⟨w.order, le_rfl⟩

theorem scattering_exists (w : Wave a b k dk θ p q) :
    ∃ P Q : ℝ → ℂ,
      (∀ x ∈ Icc a b, HasDerivAt P (Q x) x) ∧
      (∀ x ∈ Icc a b, HasDerivAt Q (-(↑(k x):ℂ)^2 * P x) x) ∧
      F k θ P Q a = 1 ∧ B k θ P Q b = 0 ∧
      B k θ P Q a = reflect (F k θ p q b) (B k θ p q b) ∧
      F k θ P Q b = transmit (F k θ p q b) := by
  let r := reflect (F k θ p q b) (B k θ p q b)
  obtain ⟨ef,eb⟩ := input_output (flux_endpoint w)
  refine ⟨mix p r, mix q r, fun x hx => mix_deriv (w.deriv_p x hx) r,
      fun x hx => mix_equation (w.equation x hx) r, ?_, ?_, ?_, ?_⟩
  · simp [mix_F,w.input_f,w.input_b]
  · rw [mix_B]
    exact eb
  · simp [mix_B,w.input_f,w.input_b,r]
  · rw [mix_F]
    exact ef

theorem constant_pair (h : Column a b c u v) (g z : ℝ → ℂ)
    (df : ∀ t ∈ Icc a b, HasDerivAt g (c t * z t) t)
    (db : ∀ t ∈ Icc a b, HasDerivAt z (conj (c t) * g t) t) :
    conj (u b) * g b - conj (v b) * z b = g a ∧ u b * z b - v b * g b = z a := by
  have zero (f : ℝ → ℂ) (d : ∀ t ∈ Icc a b, HasDerivAt f 0 t) : f b = f a := by
    rw [← uIcc_of_le h.order] at d
    have i := integral_eq_sub_of_hasDerivAt (f' := fun _ => (0:ℂ)) d
      (continuous_const.intervalIntegrable a b)
    rw [intervalIntegral.integral_zero] at i
    exact sub_eq_zero.mp i.symm
  constructor
  · have d : ∀ t ∈ Icc a b, HasDerivAt
        (fun x => conj (u x) * g x - conj (v x) * z x) 0 t := by
      intro x hx
      convert! ((conj_deriv (h.forward x hx)).mul (df x hx)).sub
        ((conj_deriv (h.backward x hx)).mul (db x hx)) using 1
      simp only [map_mul,starRingEnd_apply,star_star]
      ring
    simpa only [h.left,h.right,map_one,map_zero,one_mul,zero_mul,sub_zero] using zero _ d
  · have d : ∀ t ∈ Icc a b, HasDerivAt
        (fun x => u x * z x - v x * g x) 0 t := by
      intro x hx
      convert! ((h.forward x hx).mul (db x hx)).sub
        ((h.backward x hx).mul (df x hx)) using 1
      ring
    simpa only [h.left,h.right,one_mul,zero_mul,sub_zero] using zero _ d

theorem scattering_unique (w : Wave a b k dk θ p q) (P Q : ℝ → ℂ)
    (dP : ∀ x ∈ Icc a b, HasDerivAt P (Q x) x)
    (dQ : ∀ x ∈ Icc a b, HasDerivAt Q (-(↑(k x):ℂ)^2 * P x) x)
    (ga : F k θ P Q a = 1) (zb : B k θ P Q b = 0) :
    B k θ P Q a = reflect (F k θ p q b) (B k θ p q b) ∧
    F k θ P Q b = transmit (F k θ p q b) := by
  obtain ⟨e,j⟩ := constant_pair (column_of_wave w) (F k θ P Q) (B k θ P Q)
    (fun x hx => deriv_forward (w.deriv_k x hx) (w.positive x hx)
      (dP x hx) (dQ x hx) (w.phase x hx))
    (fun x hx => deriv_backward (w.deriv_k x hx) (w.positive x hx)
      (dP x hx) (dQ x hx) (w.phase x hx))
  rw [zb,ga,mul_zero,sub_zero] at e
  rw [zb,mul_zero,zero_sub] at j
  have d := eq_inv_of_mul_eq_one_right e
  unfold reflect transmit
  rw [← j,d,div_eq_mul_inv,neg_mul]
  exact ⟨rfl,rfl⟩

/-- Final scalar scattering certificate. Both amplitudes are in the rotating frame.
    Requires a fundamental solution, not existence theory for the input wave. -/
theorem certificate (w : Wave a b k dk θ p q) (P Q : ℝ → ℂ)
    (dP : ∀ x ∈ Icc a b, HasDerivAt P (Q x) x)
    (dQ : ∀ x ∈ Icc a b, HasDerivAt Q (-(↑(k x):ℂ)^2 * P x) x)
    (ga : F k θ P Q a = 1) (zb : B k θ P Q b = 0)
    {η : ℝ} (hb : (∫ x in a..b, |dk x / (2 * k x)|) ≤ η) (he : η < 1) :
    ‖F k θ P Q b‖^2 + ‖B k θ P Q a‖^2 = 1 ∧
      ‖B k θ P Q a‖ ≤ η ∧ ‖F k θ P Q b - 1‖ ≤ η^2 / √(1-η^2) := by
  obtain ⟨r,z⟩ := scattering_unique w P Q dP dQ ga zb
  rw [r,z]
  rw [← budget_twist k dk θ] at hb
  exact ⟨conservation (flux_endpoint w), reflection_bound (column_of_wave w) hb he,
    transmission_bound (column_of_wave w) hb he⟩

end
end Scatter

#print axioms Scatter.conj_deriv
#print axioms Scatter.flux_deriv
#print axioms Scatter.flux
#print axioms Scatter.continuous_f
#print axioms Scatter.continuous_b
#print axioms Scatter.budget_nn
#print axioms Scatter.budget_conj
#print axioms Scatter.step
#print axioms Scatter.unit_lower
#print axioms Scatter.back_bound
#print axioms Scatter.front_bound
#print axioms Scatter.input_output
#print axioms Scatter.conservation
#print axioms Scatter.reflection_bound
#print axioms Scatter.transmission_bound
#print axioms Scatter.deriv_X
#print axioms Scatter.deriv_Y
#print axioms Scatter.rot_unit
#print axioms Scatter.deriv_rot
#print axioms Scatter.deriv_forward
#print axioms Scatter.deriv_backward
#print axioms Scatter.budget_twist
#print axioms Scatter.column_of_wave
#print axioms Scatter.mix_deriv
#print axioms Scatter.mix_equation
#print axioms Scatter.mix_F
#print axioms Scatter.mix_B
#print axioms Scatter.flux_endpoint
#print axioms Scatter.scattering_exists
#print axioms Scatter.constant_pair
#print axioms Scatter.scattering_unique
#print axioms Scatter.certificate
