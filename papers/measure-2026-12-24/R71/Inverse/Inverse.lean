import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Analysis.Calculus.TangentCone.Real
import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

open Set Filter Topology

namespace ProbeInverse

variable {R : ℝ} {ρ ρ₁ ρ₂ L L₁ L₂ F G H K : ℝ → ℝ}

noncomputable def gap (ρ : ℝ → ℝ) (x : ℝ) := ρ x - ρ (x/2)

/-- The inputs are derivative data of the three moments, not derivatives of the response. -/
structure MomentData (R : ℝ) (ρ L : ℝ → ℝ) where
  A₄ : ℝ → ℝ
  A₆ : ℝ → ℝ
  A₈ : ℝ → ℝ
  d₄ : ∀ x ∈ Ioc 0 R, HasDerivWithinAt A₄ (x^4*gap ρ x) (Ioc 0 R) x
  d₆ : ∀ x ∈ Ioc 0 R, HasDerivWithinAt A₆ (x^6*gap ρ x) (Ioc 0 R) x
  d₈ : ∀ x ∈ Ioc 0 R, HasDerivWithinAt A₈ (x^8*gap ρ x) (Ioc 0 R) x
  read : ∀ x ∈ Ioc 0 R, L (x^2) = x^4*A₄ x - 2*x^2*A₆ x + A₈ x

/-- Differentiation in z=x² represented on the positive x interval.
    At the upper endpoint only derivatives from the left are used. -/
def Step (R : ℝ) (F H : ℝ → ℝ) : Prop :=
  ∀ x ∈ Ioc 0 R, HasDerivWithinAt F (2*x*H x) (Ioc 0 R) x

noncomputable def first (m : MomentData R ρ L) (x : ℝ) := 2*x^2*m.A₄ x - 2*m.A₆ x
noncomputable def second (m : MomentData R ρ L) (x : ℝ) := 2*m.A₄ x
noncomputable def third (ρ : ℝ → ℝ) (x : ℝ) := x^3*gap ρ x

theorem firstStep (m : MomentData R ρ L) :
    Step R (fun x => L (x^2)) (first m) := by
  intro x hx
  have d : HasDerivWithinAt (fun y : ℝ => y) 1 (Ioc 0 R) x :=
    (hasDerivAt_id' x).hasDerivWithinAt
  have h₁ := (d.fun_pow 4).fun_mul (m.d₄ x hx)
  have h₂ := ((d.fun_pow 2).const_mul 2).fun_mul (m.d₆ x hx)
  have h := (h₁.fun_sub h₂).fun_add (m.d₈ x hx)
  apply (h.congr (f₁ := fun y => L (y^2)) m.read (m.read x hx)).congr_deriv
  unfold first
  ring

theorem secondStep (m : MomentData R ρ L) :
    Step R (first m) (second m) := by
  intro x hx
  have d : HasDerivWithinAt (fun y : ℝ => y) 1 (Ioc 0 R) x :=
    (hasDerivAt_id' x).hasDerivWithinAt
  have h := ((d.fun_pow 2).const_mul 2).fun_mul (m.d₄ x hx)
  apply (h.fun_sub ((m.d₆ x hx).const_mul 2)).congr_deriv
  unfold second
  ring

theorem thirdStep (m : MomentData R ρ L) : Step R (second m) (third ρ) := by
  intro x hx
  apply ((m.d₄ x hx).const_mul 2).congr_deriv
  unfold third
  ring

theorem sameStep (h : Step R F H) (k : Step R G K) (e : EqOn F G (Ioc 0 R)) :
    EqOn H K (Ioc 0 R) := by
  intro x hx
  have hG := (k x hx).congr (f₁ := F) (fun y hy => e hy) (e hx)
  have hu := uniqueDiffOn_Ioc 0 R x hx
  have he := ((h x hx).derivWithin hu).symm.trans (hG.derivWithin hu)
  exact mul_left_cancel₀ (mul_ne_zero (by norm_num : (2 : ℝ) ≠ 0) hx.1.ne') he

theorem sameGap (m : MomentData R ρ₁ L₁) (n : MomentData R ρ₂ L₂)
    (e : EqOn L₁ L₂ (Icc 0 (R^2))) :
    EqOn (gap ρ₁) (gap ρ₂) (Ioc 0 R) := by
  have h : EqOn (fun x => L₁ (x^2)) (fun x => L₂ (x^2)) (Ioc 0 R) := by
    intro x hx
    exact e ⟨sq_nonneg x, pow_le_pow_left₀ hx.1.le hx.2 2⟩
  have h₁ := sameStep (firstStep m) (firstStep n) h
  have h₂ := sameStep (secondStep m) (secondStep n) h₁
  have h₃ := sameStep (thirdStep m) (thirdStep n) h₂
  intro x hx
  exact mul_left_cancel₀ (pow_ne_zero 3 hx.1.ne') (h₃ hx)

/-- The kernel consists of additive constants for profiles continuous at zero. -/
theorem gapKernel (h : EqOn (gap ρ₁) (gap ρ₂) (Ioc 0 R))
    (hc : ContinuousWithinAt (fun x => ρ₁ x - ρ₂ x) (Icc 0 R) 0) :
    ∀ x ∈ Icc 0 R, ρ₁ x - ρ₂ x = ρ₁ 0 - ρ₂ 0 := by
  intro x hx
  rcases hx.1.eq_or_lt with e | xpos
  · rw [← e]
  let u : ℕ → ℝ := fun n => x * (1/2 : ℝ)^n
  have hu : ∀ n, u n ∈ Ioc 0 R := by
    intro n
    have hp : (1/2 : ℝ)^n ≤ 1 := pow_le_one₀ (by norm_num) (by norm_num)
    exact ⟨mul_pos xpos (pow_pos (by norm_num) _),
      le_trans (mul_le_of_le_one_right xpos.le hp) hx.2⟩
  have he : ∀ n, ρ₁ (u n) - ρ₂ (u n) = ρ₁ x - ρ₂ x := by
    intro n
    induction n with
    | zero => simp [u]
    | succ n ih =>
      have hgap := h (hu n)
      unfold gap at hgap
      have hu2 : u (n+1) = u n / 2 := by unfold u; rw [pow_succ]; ring
      rw [hu2]
      linarith
  have ht : Tendsto u atTop (𝓝[Icc 0 R] 0) := by
    apply tendsto_nhdsWithin_iff.mpr
    constructor
    · have hp := tendsto_pow_atTop_nhds_zero_of_lt_one
        (by norm_num : (0:ℝ)≤1/2) (by norm_num)
      simpa only [mul_zero] using hp.const_mul x
    · exact Eventually.of_forall fun n => ⟨(hu n).1.le, (hu n).2⟩
  have hh : Tendsto (fun n => ρ₁ (u n) - ρ₂ (u n)) atTop (𝓝 (ρ₁ x - ρ₂ x)) :=
    tendsto_const_nhds.congr' (Eventually.of_forall fun n => (he n).symm)
  exact tendsto_nhds_unique hh (hc.tendsto.comp ht)

theorem inverse (m : MomentData R ρ₁ L₁) (n : MomentData R ρ₂ L₂)
    (c₁ : ContinuousWithinAt ρ₁ (Icc 0 R) 0)
    (c₂ : ContinuousWithinAt ρ₂ (Icc 0 R) 0)
    (origin : ρ₁ 0=ρ₂ 0) (response : EqOn L₁ L₂ (Icc 0 (R^2))) :
    EqOn ρ₁ ρ₂ (Icc 0 R) := by
  intro x hx
  have he := gapKernel (sameGap m n response) (c₁.sub c₂) x hx
  exact sub_eq_zero.mp (he.trans (sub_eq_zero.mpr origin))


noncomputable def dz (R : ℝ) (L : ℝ → ℝ) : ℝ → ℝ :=
  derivWithin L (Ioc 0 (R^2))

theorem derivativeOnZ (h : Step R F H) (e : ∀ x ∈ Ioc 0 R, L (x^2)=F x) :
    ∀ x ∈ Ioc 0 R, dz R L (x^2)=H x := by
  intro x hx
  have hr : 0≤R := hx.1.le.trans hx.2
  have hm : MapsTo Real.sqrt (Ioc 0 (R^2)) (Ioc 0 R) :=
    fun _ hy => ⟨Real.sqrt_pos.mpr hy.1, Real.sqrt_le_iff.mpr ⟨hr, hy.2⟩⟩
  have hz : x^2 ∈ Ioc 0 (R^2) := ⟨pow_pos hx.1 _,pow_le_pow_left₀ hx.1.le hx.2 _⟩
  have hs := (Real.hasDerivAt_sqrt hz.1.ne').hasDerivWithinAt (s := Ioc 0 (R^2))
  have hd := (h _ (hm hz)).comp (x^2) hs hm
  have he : ∀ y ∈ Ioc 0 (R^2), L y = (F ∘ Real.sqrt) y := by
    intro y hy
    simpa only [Real.sq_sqrt hy.1.le,Function.comp_apply] using e _ (hm hy)
  have hder := (hd.congr he (he _ hz)).derivWithin (uniqueDiffOn_Ioc 0 (R^2) _ hz)
  unfold dz
  rw [hder, Real.sqrt_sq hx.1.le]
  have hp := hx.1
  field_simp

theorem thirdDerivative (m : MomentData R ρ L) :
    ∀ x ∈ Ioc 0 R, dz R (dz R (dz R L)) (x^2) = x^3 * (ρ x - ρ (x/2)) := by
  have h₁ := derivativeOnZ (L := L) (firstStep m) (fun _ _ => rfl)
  have h₂ := derivativeOnZ (secondStep m) h₁
  exact derivativeOnZ (thirdStep m) h₂

noncomputable def moment (j : ℕ) (ρ : ℝ → ℝ) (x : ℝ) : ℝ :=
  ∫ t in (0:ℝ)..x, t^j * gap ρ t

noncomputable def transform (ρ : ℝ → ℝ) (z : ℝ) : ℝ :=
  z^2 * moment 4 ρ (Real.sqrt z) - 2*z * moment 6 ρ (Real.sqrt z) + moment 8 ρ (Real.sqrt z)

theorem momentFTC (j : ℕ) (c : Continuous ρ) (x : ℝ) :
    HasDerivWithinAt (moment j ρ) (x^j*gap ρ x) (Ioc 0 R) x := by
  have hg : Continuous (gap ρ) := c.sub (c.comp (continuous_id.div_const (2:ℝ)))
  have hf : Continuous (fun t : ℝ => t^j*gap ρ t) := (continuous_id.pow j).mul hg
  exact (intervalIntegral.integral_hasDerivAt_right (hf.intervalIntegrable 0 x)
    (hf.stronglyMeasurableAtFilter _ _) hf.continuousAt).hasDerivWithinAt

noncomputable def integralData (R : ℝ) (c : Continuous ρ) :
    MomentData R ρ (transform ρ) where
  A₄ := moment 4 ρ
  A₆ := moment 6 ρ
  A₈ := moment 8 ρ
  d₄ := fun x _ => momentFTC 4 c x
  d₆ := fun x _ => momentFTC 6 c x
  d₈ := fun x _ => momentFTC 8 c x
  read := by
    intro x hx
    unfold transform
    rw [Real.sqrt_sq hx.1.le]
    ring

theorem integralInverse (c₁ : Continuous ρ₁) (c₂ : Continuous ρ₂)
    (origin : ρ₁ 0 = ρ₂ 0)
    (response : EqOn (transform ρ₁) (transform ρ₂) (Icc 0 (R^2))) :
    EqOn ρ₁ ρ₂ (Icc 0 R) :=
  inverse (integralData R c₁) (integralData R c₂)
    c₁.continuousWithinAt c₂.continuousWithinAt origin response

theorem localMomentFTC (j : ℕ) (c : ContinuousOn ρ (Icc 0 R))
    (x : ℝ) (hx : x ∈ Ioc 0 R) :
    HasDerivWithinAt (moment j ρ) (x^j*gap ρ x) (Ioc 0 R) x := by
  let clip : ℝ → ℝ := fun t => max 0 (min t R)
  have hclip : Continuous clip := continuous_const.max (continuous_id.min continuous_const)
  have hclip' : ∀ t, clip t ∈ Icc 0 R := fun t =>
    ⟨le_max_left _ _, max_le (hx.1.le.trans hx.2) (min_le_right _ _)⟩
  have c' : Continuous (ρ ∘ clip) := c.comp_continuous hclip hclip'
  have e : ∀ y ∈ Icc 0 R, gap (ρ ∘ clip) y = gap ρ y := by
    intro y hy
    have h₁ : y/2≤R := by linarith [hy.1,hy.2]
    have h₂ : 0≤y/2 := by linarith [hy.1]
    simp only [gap, Function.comp_apply, clip, min_eq_left hy.2, max_eq_right hy.1,
      min_eq_left h₁, max_eq_right h₂]
  have he : ∀ y ∈ Ioc 0 R, moment j ρ y=moment j (ρ ∘ clip) y := by
    intro y hy
    apply intervalIntegral.integral_congr
    intro t ht
    rw [uIcc_of_le hy.1.le] at ht
    exact congrArg (fun z => t^j * z) (e t ⟨ht.1, ht.2.trans hy.2⟩).symm
  have h := momentFTC (R := R) j c' x
  rw [e x ⟨hx.1.le, hx.2⟩] at h
  exact h.congr he (he x hx)

noncomputable def localData (c : ContinuousOn ρ (Icc 0 R)) :
    MomentData R ρ (transform ρ) where
  A₄ := moment 4 ρ
  A₆ := moment 6 ρ
  A₈ := moment 8 ρ
  d₄ := localMomentFTC 4 c
  d₆ := localMomentFTC 6 c
  d₈ := localMomentFTC 8 c
  read := by
    intro x hx
    unfold transform
    rw [Real.sqrt_sq hx.1.le]
    ring

theorem allRadii (hR : 0 < R)
    (c₁ : ContinuousOn ρ₁ (Icc 0 R)) (c₂ : ContinuousOn ρ₂ (Icc 0 R))
    (response : EqOn (transform ρ₁) (transform ρ₂) (Icc 0 (R^2))) :
    ∀ x ∈ Icc 0 R, ρ₁ x - ρ₂ x = ρ₁ 0 - ρ₂ 0 :=
  gapKernel (sameGap (localData c₁) (localData c₂) response)
    ((c₁ 0 ⟨le_rfl,hR.le⟩).sub (c₂ 0 ⟨le_rfl,hR.le⟩))

noncomputable def dR (R : ℝ) (F : ℝ → ℝ) : ℝ → ℝ :=
  derivWithin F (Icc 0 R)

theorem sameDerivative (e : EqOn F G (Icc 0 R)) :
    EqOn (dR R F) (dR R G) (Icc 0 R) :=
  fun _ hx => derivWithin_congr e (e hx)

/-- Origin jets furnished by the dynamical expansion. -/
structure Launch (R : ℝ) (ρ : ℝ → ℝ) (k : ℝ) : Prop where
  c : ContinuousOn ρ (Icc 0 R)
  pos : 0 < ρ 0
  twist : k ≠ 0
  two : dR R (dR R ρ) 0 = k^2 * (ρ 0)^3
  three : dR R (dR R (dR R ρ)) 0 = 4 * ρ 0 * (dR R (dR R ρ) 0)

theorem densityAndTwist {k₁ k₂ : ℝ} (hR : 0 < R)
    (p : Launch R ρ₁ k₁) (q : Launch R ρ₂ k₂)
    (response : EqOn (transform ρ₁) (transform ρ₂) (Icc 0 (R^2))) :
    EqOn ρ₁ ρ₂ (Icc 0 R) ∧ k₁^2=k₂^2 := by
  have e := allRadii hR p.c q.c response
  have shifted : EqOn ρ₁ (fun x => ρ₂ x + (ρ₁ 0-ρ₂ 0)) (Icc 0 R) := by
    intro x hx
    linarith [e x hx]
  have eq₁ : EqOn (dR R ρ₁) (dR R ρ₂) (Icc 0 R) := by
    intro x hx
    exact (sameDerivative shifted hx).trans (derivWithin_add_const (f := ρ₂) _)
  have hz : (0:ℝ) ∈ Icc 0 R := ⟨le_rfl,hR.le⟩
  have d2 := sameDerivative eq₁ hz
  have d3 := sameDerivative (sameDerivative eq₁) hz
  have nz : dR R (dR R ρ₁) 0 ≠ 0 := by
    rw [p.two]
    exact mul_ne_zero (pow_ne_zero 2 p.twist) (pow_ne_zero 3 p.pos.ne')
  rw [p.three,q.three,←d2] at d3
  have same : ρ₁ 0=ρ₂ 0 := by linarith [mul_right_cancel₀ nz d3]
  rw [p.two,q.two,←same] at d2
  refine ⟨?_,mul_right_cancel₀ (pow_ne_zero 3 p.pos.ne') d2⟩
  intro x hx
  linarith [e x hx]

noncomputable def elapsed (ρ : ℝ → ℝ) (x : ℝ) : ℝ :=
  ∫ t in (0:ℝ)..x, ρ t

noncomputable def radiusSq (R : ℝ) (ρ : ℝ → ℝ) (k x : ℝ) : ℝ :=
  2/k^2 * ∫ t in (0:ℝ)..x, Real.exp (-2*elapsed ρ t) * dR R ρ t / (ρ t)^3

theorem radiusAgreement {k₁ k₂ : ℝ} (e : EqOn ρ₁ ρ₂ (Icc 0 R)) (h : k₁^2=k₂^2) :
    EqOn (radiusSq R ρ₁ k₁) (radiusSq R ρ₂ k₂) (Icc 0 R) := by
  have time : EqOn (elapsed ρ₁) (elapsed ρ₂) (Icc 0 R) := by
    intro x hx
    apply intervalIntegral.integral_congr
    intro t ht
    rw [uIcc_of_le hx.1] at ht
    exact e ⟨ht.1,ht.2.trans hx.2⟩
  intro x hx
  unfold radiusSq
  rw [h]
  apply congrArg (fun y : ℝ => 2/k₂^2*y)
  apply intervalIntegral.integral_congr
  intro t ht
  rw [uIcc_of_le hx.1] at ht
  have mem : t ∈ Icc 0 R := ⟨ht.1,ht.2.trans hx.2⟩
  simp only [time mem,sameDerivative e mem,e mem]

/-- Travel density and twist determine every nonnegative radius obeying the
    integrated trajectory identity. -/
theorem responseToMetric {k₁ k₂ : ℝ} (hR : 0<R)
    (p : Launch R ρ₁ k₁) (q : Launch R ρ₂ k₂)
    (response : EqOn (transform ρ₁) (transform ρ₂) (Icc 0 (R^2)))
    (m₁ : ∀ x ∈ Icc 0 R, 0≤F x ∧ (F x)^2=radiusSq R ρ₁ k₁ x)
    (m₂ : ∀ x ∈ Icc 0 R, 0≤G x ∧ (G x)^2=radiusSq R ρ₂ k₂ x) :
    EqOn F G (Icc 0 R) := by
  obtain ⟨e,h⟩ := densityAndTwist hR p q response
  intro x hx
  obtain ⟨f₁,f₂⟩ := m₁ x hx
  obtain ⟨g₁,g₂⟩ := m₂ x hx
  have eq := f₂.trans ((radiusAgreement e h hx).trans g₂.symm)
  exact (Real.sqrt_sq f₁).symm.trans ((congrArg Real.sqrt eq).trans (Real.sqrt_sq g₁))

/-- Differentiate the actual two-radius composition, using a right derivative at zero. -/
theorem addToDerivative {B : ℝ → ℝ} {x : ℝ} (hx : 0<x) (hr : x<R)
    (z : B 0=0) (norm : HasDerivWithinAt B 1 (Icc 0 R) 0)
    (law : ∀ w ∈ Icc 0 (R-x), B (x+w)=(B x+B w)/(1+B x*B w))
    {b : ℝ} (db : HasDerivWithinAt B b (Ioc 0 R) x) :
    b=1-(B x)^2 := by
  have hu : (0:ℝ) ∈ Icc 0 (R-x) := ⟨le_rfl,by linarith⟩
  have un := uniqueDiffOn_Icc (sub_pos.mpr hr) 0 hu
  have hm : MapsTo (fun y => x+y) (Icc 0 (R-x)) (Ioc 0 R) := by
    intro y hy
    exact ⟨by linarith [hy.1], by linarith [hy.2]⟩
  have hdb : HasDerivWithinAt B b (Ioc 0 R) (x+0) := by simpa using db
  have hd := hdb.comp 0 (((hasDerivAt_id' (0 : ℝ)).const_add x).hasDerivWithinAt) hm
  have hn := norm.mono (show Icc 0 (R-x) ⊆ Icc 0 R from
    fun y hy => ⟨hy.1,by linarith [hy.2]⟩)
  have hq := (hn.const_add (B x)).div ((hn.const_mul (B x)).const_add 1)
    (by simp [z])
  have he := (hd.derivWithin un).symm.trans
    ((hq.congr (f₁ := B ∘ (fun y => x+y)) law (law 0 hu)).derivWithin un)
  simpa [z,pow_two] using he

/-- The bounded-ratio evolution forces the radial equation wherever S is positive. -/
theorem radialLaw {S V B : ℝ → ℝ} {x a : ℝ} (hx : x ∈ Ioc 0 R)
    (hs : HasDerivWithinAt S (V x) (Ioc 0 R) x)
    (hv : HasDerivWithinAt V a (Ioc 0 R) x)
    (hb : HasDerivWithinAt B (1-(B x)^2) (Ioc 0 R) x)
    (h : EqOn B (S/V) (Ioc 0 R)) (pos : 0<S x) (hn : V x≠0) :
    a=S x := by
  have hd := (hs.div hv hn).congr (f₁ := B) (fun y hy => h hy) (h hx)
  have hu := uniqueDiffOn_Ioc 0 R x hx
  have he := (hd.derivWithin hu).symm.trans (hb.derivWithin hu)
  rw [h hx, Pi.div_apply] at he
  field_simp at he
  apply mul_left_cancel₀ pos.ne'
  linarith


theorem compositionToRadial {S V B : ℝ → ℝ} {x a : ℝ}
    (hx : 0<x) (hr : x<R) (pos : 0<S x) (hn : V x≠0)
    (hs : HasDerivWithinAt S (V x) (Ioc 0 R) x)
    (hv : HasDerivWithinAt V a (Ioc 0 R) x)
    (h : EqOn B (S/V) (Ioc 0 R))
    (z : B 0=0) (norm : HasDerivWithinAt B 1 (Icc 0 R) 0)
    (law : ∀ w ∈ Icc 0 (R-x), B (x+w)=(B x+B w)/(1+B x*B w)) :
    a=S x := by
  have mem : x ∈ Ioc 0 R := ⟨hx,hr.le⟩
  have hd := (hs.div hv hn).congr (f₁ := B) (fun _ hy => h hy) (h mem)
  exact radialLaw mem hs hv (hd.congr_deriv (addToDerivative hx hr z norm law hd)) h pos hn


/-- Positive outward leg, specified by its differential equation in radius.
    V and A are first and second derivatives of the angular scale S. -/
noncomputable def gain (ρ V : ℝ → ℝ) (k x : ℝ) :=
  k^2 * (Real.exp (2*elapsed ρ x) * V x * (ρ x)^3)

structure Outward (R : ℝ) (ρ S V A : ℝ → ℝ) (k : ℝ) : Prop where
  twist : k ≠ 0
  pole : S 0 = 0
  unit : V 0 = 1
  regular : A 0 = 0
  smooth : DifferentiableWithinAt ℝ A (Icc 0 R) 0
  nonneg : ∀ x ∈ Icc 0 R, 0 ≤ S x
  speed : ∀ x ∈ Icc 0 R, 0 < ρ x
  scale : ∀ x ∈ Icc 0 R, HasDerivAt S (V x) x
  slope : ∀ x ∈ Icc 0 R, HasDerivAt V (A x) x
  flow : ∀ x ∈ Icc 0 R,
    HasDerivWithinAt ρ (S x * gain ρ V k x) (Icc 0 R) x

variable {S V A : ℝ → ℝ} {k : ℝ}

theorem timeFTC (c : ContinuousOn ρ (Icc 0 R))
    (x : ℝ) (hx : x ∈ Icc 0 R) :
    HasDerivWithinAt (elapsed ρ) (ρ x) (Icc 0 R) x := by
  let clip : ℝ → ℝ := fun t => max 0 (min t R)
  have hclip : Continuous clip := continuous_const.max (continuous_id.min continuous_const)
  have c' : Continuous (ρ ∘ clip) := c.comp_continuous hclip (fun t =>
    ⟨le_max_left _ _, max_le (hx.1.trans hx.2) (min_le_right _ _)⟩)
  have e : ∀ t ∈ Icc 0 R, ρ t = (ρ ∘ clip) t := by
    intro t ht
    simp only [Function.comp_apply,clip,min_eq_left ht.2,max_eq_right ht.1]
  have he : ∀ y ∈ Icc 0 R, elapsed ρ y = elapsed (ρ ∘ clip) y := by
    intro y hy
    apply intervalIntegral.integral_congr
    intro t ht
    rw [uIcc_of_le hy.1] at ht
    exact e t ⟨ht.1,ht.2.trans hy.2⟩
  have h : HasDerivWithinAt (elapsed (ρ ∘ clip)) ((ρ ∘ clip) x) (Icc 0 R) x :=
    (intervalIntegral.integral_hasDerivAt_right (c'.intervalIntegrable 0 x)
      (c'.stronglyMeasurableAtFilter _ _) c'.continuousAt).hasDerivWithinAt
  rw [←e x hx] at h
  exact h.congr he (he x hx)

theorem integratedRadius (hR : 0<R) (p : Outward R ρ S V A k) :
    ∀ x ∈ Icc 0 R, 0 ≤ S x ∧ (S x)^2 = radiusSq R ρ k x := by
  intro x hx
  refine ⟨p.nonneg x hx, ?_⟩
  have sub : uIcc 0 x ⊆ Icc 0 R := by
    rw [uIcc_of_le hx.1]
    exact fun _ hy => ⟨hy.1,hy.2.trans hx.2⟩
  have hd : ∀ t ∈ uIcc 0 x,
      HasDerivAt (fun z => (S z)^2) (2*S t*V t) t := by
    intro t ht
    apply ((p.scale t (sub ht)).fun_pow 2).congr_deriv
    ring
  have hv : ContinuousOn (fun z => 2*S z*V z) (uIcc 0 x) := by
    intro t ht
    exact ((continuousAt_const.mul (p.scale t (sub ht)).continuousAt).mul
      (p.slope t (sub ht)).continuousAt).continuousWithinAt
  have ft := intervalIntegral.integral_eq_sub_of_hasDerivAt hd hv.intervalIntegrable
  rw [p.pole] at ft
  simp only [zero_pow (by decide : 2 ≠ 0),sub_zero] at ft
  rw [←ft]
  unfold radiusSq
  rw [←intervalIntegral.integral_const_mul]
  apply intervalIntegral.integral_congr
  intro t ht
  have dx : dR R ρ t = S t * gain ρ V k t :=
    (p.flow t (sub ht)).derivWithin (uniqueDiffOn_Icc hR t (sub ht))
  have hn := (p.speed t (sub ht)).ne'
  have hk := p.twist
  dsimp only
  rw [dx,gain,neg_mul, Real.exp_neg]
  have hp := (Real.exp_pos (2*elapsed ρ t)).ne'
  field_simp

/-- The derivative of gain along the radial equation. -/
noncomputable def gainSlope (ρ S V A : ℝ → ℝ) (k x : ℝ) :=
  k^2 * ((Real.exp (2*elapsed ρ x)*(2*ρ x)*V x + Real.exp (2*elapsed ρ x)*A x)*(ρ x)^3
    + Real.exp (2*elapsed ρ x)*V x*(3*(ρ x)^2*(S x*gain ρ V k x)))

theorem gainDerivative (p : Outward R ρ S V A k)
    (x : ℝ) (hx : x ∈ Icc 0 R) :
    HasDerivWithinAt (gain ρ V k) (gainSlope ρ S V A k x) (Icc 0 R) x := by
  have c : ContinuousOn ρ (Icc 0 R) := fun t ht => (p.flow t ht).continuousWithinAt
  have h := ((timeFTC c x hx).const_mul 2).exp
  have v := (p.slope x hx).hasDerivWithinAt (s := Icc 0 R)
  have d := (p.flow x hx).fun_pow 3
  apply (((h.fun_mul v).fun_mul d).const_mul (k^2)).congr_deriv
  unfold gainSlope
  ring

theorem slopeRegularity (hR : 0 < R) (p : Outward R ρ S V A k) :
    DifferentiableWithinAt ℝ (gainSlope ρ S V A k) (Icc 0 R) 0 := by
  have hz : (0:ℝ) ∈ Icc 0 R := ⟨le_rfl,hR.le⟩
  have c : ContinuousOn ρ (Icc 0 R) := fun t ht => (p.flow t ht).continuousWithinAt
  have e := ((timeFTC c 0 hz).const_mul 2).exp.differentiableWithinAt
  have v := (p.slope 0 hz).hasDerivWithinAt (s := Icc 0 R) |>.differentiableWithinAt
  have s := (p.scale 0 hz).hasDerivWithinAt (s := Icc 0 R) |>.differentiableWithinAt
  have g := (gainDerivative p 0 hz).differentiableWithinAt
  have t := (p.flow 0 hz).differentiableWithinAt
  have j := ((e.fun_mul (t.const_mul 2)).fun_mul v).fun_add (e.fun_mul p.smooth)
  have f := ((t.fun_pow 2).const_mul 3).fun_mul (s.fun_mul g)
  exact ((j.fun_mul (t.fun_pow 3)).fun_add ((e.fun_mul v).fun_mul f)).const_mul (k^2)

/-- Recover both nonzero launch coefficients by differentiating the radial equation.
    No values of the second or third derivatives of density are assumed. -/
theorem launchFromMotion (hR : 0<R) (p : Outward R ρ S V A k) :
    Launch R ρ k := by
  have hz : (0:ℝ) ∈ Icc 0 R := ⟨le_rfl,hR.le⟩
  have c : ContinuousOn ρ (Icc 0 R) := fun t ht => (p.flow t ht).continuousWithinAt
  have one : EqOn (dR R ρ) (fun t => S t * gain ρ V k t) (Icc 0 R) :=
    fun t ht => (p.flow t ht).derivWithin (uniqueDiffOn_Icc hR t ht)
  have two : EqOn (dR R (dR R ρ))
      (fun t => V t*gain ρ V k t + S t*gainSlope ρ S V A k t) (Icc 0 R) := by
    intro t ht
    have hs := (p.scale t ht).hasDerivWithinAt (s := Icc 0 R)
    exact (sameDerivative one ht).trans
      ((hs.fun_mul (gainDerivative p t ht)).derivWithin (uniqueDiffOn_Icc hR t ht))
  have ga := gainDerivative p 0 hz
  have hv := (p.slope 0 hz).hasDerivWithinAt (s := Icc 0 R)
  have hs := (p.scale 0 hz).hasDerivWithinAt (s := Icc 0 R)
  have gb := (slopeRegularity hR p).hasDerivWithinAt
  have gg := (hv.fun_mul ga).fun_add (hs.fun_mul gb)
  have three := (sameDerivative two hz).trans (gg.derivWithin (uniqueDiffOn_Icc hR 0 hz))
  refine ⟨c,p.speed 0 hz,p.twist,?_,?_⟩
  · rw [two hz]
    simp [p.pole,p.unit,gain,elapsed]
  · rw [three,two hz]
    simp [p.pole,p.unit,p.regular,gainSlope,gain,elapsed]
    ring

/-- The integral response and smooth positive radial dynamics determine the
    density, squared twist and angular scale on the entire observed segment. -/
theorem inverseFromMotion {S₁ V₁ A₁ S₂ V₂ A₂ : ℝ → ℝ} {k₁ k₂ : ℝ}
    (hR : 0<R) (p : Outward R ρ₁ S₁ V₁ A₁ k₁) (q : Outward R ρ₂ S₂ V₂ A₂ k₂)
    (response : EqOn (transform ρ₁) (transform ρ₂) (Icc 0 (R^2))) :
    EqOn ρ₁ ρ₂ (Icc 0 R) ∧ k₁^2 = k₂^2 ∧ EqOn S₁ S₂ (Icc 0 R) := by
  have f := launchFromMotion hR p
  have g := launchFromMotion hR q
  obtain ⟨e,h⟩ := densityAndTwist hR f g response
  exact ⟨e,h,responseToMetric hR f g response (integratedRadius hR p) (integratedRadius hR q)⟩

noncomputable def shape (y : ℝ) := 16*y^4*(1-y^2)^2

noncomputable def readAt (ρ : ℝ → ℝ) (x : ℝ) :=
  ∫ t in (0:ℝ)..x, shape (t/x)*ρ t

noncomputable def compensated (ρ : ℝ → ℝ) (x : ℝ) :=
  1/2*readAt ρ x - readAt ρ (x/2)

theorem halfReading (ρ : ℝ → ℝ) (x : ℝ) :
    (∫ t in (0:ℝ)..x, shape (t/x)*ρ (t/2)) = 2*readAt ρ (x/2) := by
  have e := intervalIntegral.integral_comp_div (a := 0) (b := x)
    (fun t : ℝ => shape (t/(x/2))*ρ t) (by norm_num : (2:ℝ) ≠ 0)
  rw [zero_div,smul_eq_mul] at e
  refine Eq.trans ?_ e
  apply intervalIntegral.integral_congr
  intro t _
  dsimp only
  rw [div_div_div_cancel_right₀ (by norm_num : (2:ℝ) ≠ 0)]

theorem measuredTransform (c : ContinuousOn ρ (Icc 0 R)) (x : ℝ) (hx : x ∈ Ioc 0 R) :
    transform ρ (x^2) = (x^2)^4/8*compensated ρ x := by
  have sub : uIcc 0 x ⊆ Icc 0 R := by
    rw [uIcc_of_le hx.1.le]
    exact fun _ hy => ⟨hy.1,hy.2.trans hx.2⟩
  have ch : ContinuousOn (fun t => ρ (t/2)) (uIcc 0 x) := by
    refine c.comp (continuousOn_id.div_const (2:ℝ)) ?_
    intro t ht
    have h := sub ht
    exact ⟨by dsimp; linarith [h.1],by dsimp; linarith [h.1,h.2]⟩
  have cs : ContinuousOn (fun t => shape (t/x)) (uIcc 0 x) := by
    have h := continuousOn_id (s := uIcc 0 x) |>.div_const x
    exact (continuousOn_const.fun_mul (h.pow 4)).fun_mul
      ((continuousOn_const.sub (h.pow 2)).pow 2)
  have cd : ContinuousOn (gap ρ) (uIcc 0 x) := (c.mono sub).sub ch
  have hint (j : ℕ) : IntervalIntegrable (fun t => t^j * gap ρ t) MeasureTheory.volume 0 x :=
    ((continuousOn_id.pow j).fun_mul cd).intervalIntegrable
  have h₄ := (hint 4).const_mul ((x^2)^2)
  have h₆ := (hint 6).const_mul (2*x^2)
  have h₈ := hint 8
  have e : compensated ρ x = 1/2 *
      ∫ t in (0:ℝ)..x, shape (t/x)*ρ t - shape (t/x)*ρ (t/2) := by
    rw [intervalIntegral.integral_sub (cs.fun_mul (c.mono sub)).intervalIntegrable
      (cs.fun_mul ch).intervalIntegrable, halfReading]
    unfold compensated readAt
    ring
  unfold transform moment
  rw [Real.sqrt_sq hx.1.le,e,←mul_assoc,←intervalIntegral.integral_const_mul,
    ←intervalIntegral.integral_const_mul,←intervalIntegral.integral_sub h₄ h₆,
    ←intervalIntegral.integral_add (h₄.sub h₆) h₈,←intervalIntegral.integral_const_mul]
  apply intervalIntegral.integral_congr
  intro t _
  dsimp only [shape,gap]
  have hp := hx.1.ne'
  field_simp
  ring

/-- A single theorem from compensated, finite-radius integrals to uniqueness
    of the outward density, squared twist and angular scale. -/
theorem compensatedInverse {S₁ V₁ A₁ S₂ V₂ A₂ : ℝ → ℝ} {k₁ k₂ : ℝ}
    (hR : 0<R) (p : Outward R ρ₁ S₁ V₁ A₁ k₁) (q : Outward R ρ₂ S₂ V₂ A₂ k₂)
    (records : EqOn (compensated ρ₁) (compensated ρ₂) (Ioc 0 R)) :
    EqOn ρ₁ ρ₂ (Icc 0 R) ∧ k₁^2 = k₂^2 ∧ EqOn S₁ S₂ (Icc 0 R) := by
  apply inverseFromMotion hR p q
  intro z hz
  rcases hz.1.eq_or_lt with zero | positive
  · rw [← zero]
    simp [transform,moment]
  have hs : Real.sqrt z ∈ Ioc 0 R :=
    ⟨Real.sqrt_pos.mpr positive, Real.sqrt_le_iff.mpr ⟨hR.le,hz.2⟩⟩
  have f := measuredTransform (launchFromMotion hR p).c _ hs
  have g := measuredTransform (launchFromMotion hR q).c _ hs
  rw [Real.sq_sqrt positive.le,records hs] at f
  rw [Real.sq_sqrt positive.le] at g
  exact f.trans g.symm

/-- U and W are the position and velocity in clock time. The positive travel
    density integrates to the inverse trajectory on the measured segment. -/
structure ClockLeg (R : ℝ) (ρ S V A U W : ℝ → ℝ) (k : ℝ) : Prop where
  twist : k ≠ 0
  pole : S 0 = 0
  unit : V 0 = 1
  regular : A 0 = 0
  smooth : DifferentiableWithinAt ℝ A (Icc 0 R) 0
  nonneg : ∀ x ∈ Icc 0 R, 0 ≤ S x
  scale : ∀ x ∈ Icc 0 R, HasDerivAt S (V x) x
  slope : ∀ x ∈ Icc 0 R, HasDerivAt V (A x) x
  c : ContinuousOn ρ (Icc 0 R)
  pos : ∀ x ∈ Icc 0 R, 0 < ρ x
  clock : ∀ x ∈ Icc 0 R, U (elapsed ρ x) = x
  velocity : ∀ x ∈ Icc 0 R, HasDerivAt U (W (elapsed ρ x)) (elapsed ρ x)
  motion : ∀ x ∈ Icc 0 R, HasDerivAt W
    (-(k^2) * Real.exp (2*elapsed ρ x) * S x * V x) (elapsed ρ x)

variable {U W : ℝ → ℝ}

theorem reciprocalSpeed (hR : 0<R) (p : ClockLeg R ρ S V A U W k) :
    ∀ x ∈ Icc 0 R, W (elapsed ρ x) = (ρ x)⁻¹ := by
  intro x hx
  have hc := (p.velocity x hx).comp_hasDerivWithinAt x (timeFTC p.c x hx)
  have hd := hc.congr (f₁ := id) (fun y hy => (p.clock y hy).symm) (p.clock x hx).symm
  have hu := uniqueDiffOn_Icc hR x hx
  exact eq_inv_of_mul_eq_one_left ((hd.derivWithin hu).symm.trans
    ((hasDerivWithinAt_id x (Icc 0 R)).derivWithin hu))

theorem fromClockLeg (hR : 0<R) (p : ClockLeg R ρ S V A U W k) :
    Outward R ρ S V A k := by
  refine ⟨p.twist,p.pole,p.unit,p.regular,p.smooth,p.nonneg,p.pos,p.scale,p.slope,?_⟩
  intro x hx
  have h := reciprocalSpeed hR p
  have hg := (p.motion x hx).comp_hasDerivWithinAt x (timeFTC p.c x hx)
  have hp := (p.pos x hx).ne'
  have he : ∀ y ∈ Icc 0 R, ρ y = ((W ∘ elapsed ρ) y)⁻¹ := by
    intro y hy
    rw [Function.comp_apply,h y hy,inv_inv]
  have hn : (W ∘ elapsed ρ) x ≠ 0 := by
    rw [Function.comp_apply,h x hx]
    exact inv_ne_zero hp
  apply ((hg.fun_inv hn).congr he (he x hx)).congr_deriv
  rw [Function.comp_apply,h x hx,gain]
  field_simp

theorem clockLegInverse {S₁ V₁ A₁ U₁ W₁ S₂ V₂ A₂ U₂ W₂ : ℝ → ℝ} {k₁ k₂ : ℝ}
    (hR : 0<R) (p : ClockLeg R ρ₁ S₁ V₁ A₁ U₁ W₁ k₁)
    (q : ClockLeg R ρ₂ S₂ V₂ A₂ U₂ W₂ k₂)
    (records : EqOn (compensated ρ₁) (compensated ρ₂) (Ioc 0 R)) :
    W₁ 0=W₂ 0 ∧ EqOn ρ₁ ρ₂ (Icc 0 R) ∧ k₁^2=k₂^2 ∧ EqOn S₁ S₂ (Icc 0 R) := by
  have h := compensatedInverse hR (fromClockLeg hR p) (fromClockLeg hR q) records
  refine ⟨?_,h⟩
  have hz : (0:ℝ) ∈ Icc 0 R := ⟨le_rfl,hR.le⟩
  have e := (reciprocalSpeed hR p 0 hz).trans
    ((congrArg (fun t : ℝ => t⁻¹) (h.1 hz)).trans (reciprocalSpeed hR q 0 hz).symm)
  simpa [elapsed] using e


/-- The ratio belongs to the first reconstruction. Every rival with the same
integrated record inherits the metric and the second-derivative law. -/
theorem readingToHyperbolic {S₁ V₁ A₁ U₁ W₁ S₂ V₂ A₂ U₂ W₂ B : ℝ → ℝ} {k₁ k₂ : ℝ}
    (hR : 0<R) (p : ClockLeg R ρ₁ S₁ V₁ A₁ U₁ W₁ k₁)
    (q : ClockLeg R ρ₂ S₂ V₂ A₂ U₂ W₂ k₂)
    (records : EqOn (compensated ρ₁) (compensated ρ₂) (Ioc 0 R))
    (pos : ∀ x ∈ Ioo 0 R, 0<S₁ x)
    (hn : ∀ x ∈ Ioo 0 R, V₁ x≠0)
    (ratio : EqOn B (S₁/V₁) (Ioc 0 R))
    (z : B 0=0) (norm : HasDerivWithinAt B 1 (Icc 0 R) 0)
    (law : ∀ x ∈ Ioo 0 R, ∀ w ∈ Icc 0 (R-x), B (x+w)=(B x+B w)/(1+B x*B w)) :
    W₁ 0=W₂ 0 ∧ k₁^2=k₂^2 ∧ EqOn ρ₁ ρ₂ (Icc 0 R) ∧
      EqOn S₁ S₂ (Icc 0 R) ∧ EqOn A₂ S₂ (Ioo 0 R) := by
  obtain ⟨v,r,k,e⟩ := clockLegInverse hR p q records
  have de : EqOn V₁ V₂ (Icc 0 R) := by
    intro t ht
    have df := (p.scale t ht).hasDerivWithinAt.derivWithin (uniqueDiffOn_Icc hR t ht)
    have dg := (q.scale t ht).hasDerivWithinAt.derivWithin (uniqueDiffOn_Icc hR t ht)
    exact df.symm.trans ((sameDerivative e ht).trans dg)
  have rr : EqOn B (S₂/V₂) (Ioc 0 R) := by
    intro t ht
    have ht' : t ∈ Icc 0 R := ⟨ht.1.le,ht.2⟩
    rw [ratio ht]
    exact congrArg₂ (fun a b : ℝ => a/b) (e ht') (de ht')
  refine ⟨v,k,r,e,?_⟩
  intro x hx
  have hx' : x ∈ Icc 0 R := ⟨hx.1.le,hx.2.le⟩
  have h₁ : 0<S₂ x := by rw [← e hx']; exact pos x hx
  have h₂ : V₂ x ≠ 0 := by rw [← de hx']; exact hn x hx
  exact compositionToRadial hx.1 hx.2 h₁ h₂ (q.scale x hx').hasDerivWithinAt
    (q.slope x hx').hasDerivWithinAt rr z norm (law x hx)

end ProbeInverse

#print axioms ProbeInverse.firstStep
#print axioms ProbeInverse.secondStep
#print axioms ProbeInverse.thirdStep
#print axioms ProbeInverse.sameStep
#print axioms ProbeInverse.sameGap
#print axioms ProbeInverse.gapKernel
#print axioms ProbeInverse.inverse
#print axioms ProbeInverse.derivativeOnZ
#print axioms ProbeInverse.thirdDerivative
#print axioms ProbeInverse.momentFTC
#print axioms ProbeInverse.integralInverse
#print axioms ProbeInverse.localMomentFTC
#print axioms ProbeInverse.allRadii
#print axioms ProbeInverse.sameDerivative
#print axioms ProbeInverse.densityAndTwist
#print axioms ProbeInverse.radiusAgreement
#print axioms ProbeInverse.responseToMetric
#print axioms ProbeInverse.addToDerivative
#print axioms ProbeInverse.radialLaw
#print axioms ProbeInverse.compositionToRadial
#print axioms ProbeInverse.timeFTC
#print axioms ProbeInverse.integratedRadius
#print axioms ProbeInverse.gainDerivative
#print axioms ProbeInverse.slopeRegularity
#print axioms ProbeInverse.launchFromMotion
#print axioms ProbeInverse.inverseFromMotion
#print axioms ProbeInverse.halfReading
#print axioms ProbeInverse.measuredTransform
#print axioms ProbeInverse.compensatedInverse
#print axioms ProbeInverse.reciprocalSpeed
#print axioms ProbeInverse.fromClockLeg
#print axioms ProbeInverse.clockLegInverse
#print axioms ProbeInverse.readingToHyperbolic
