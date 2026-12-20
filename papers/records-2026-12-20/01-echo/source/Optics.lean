import Mathlib

/-!
# A finite null pencil before its first caustic

The four-dimensional, twist-free Raychaudhuri equation, the use of an affine
parameter, and the normalization of the matter term are inputs. We prove the
calculus of the weighted integral and identify exactly when the corrected
area balance is affine. We do not assume any field equation.

References: Jacobson, gr-qc/9504004, equations (3)–(6).
Harte and Drivas, arXiv:1202.0540, equations (3.90)–(3.94).
-/

noncomputable section
open MeasureTheory Set Filter Topology

namespace OpticalBalance

/-- The integral of a density with the distance from the moving cut as weight. -/
def kernel (f : ℝ → ℝ) (L s : ℝ) : ℝ := ∫ t in s..L, (t - s) * f t

def tail (f : ℝ → ℝ) (L s : ℝ) : ℝ := ∫ t in s..L, f t

variable {f : ℝ → ℝ} {L s : ℝ}

theorem tail_deriv (hf : Continuous f) (L s : ℝ) :
    HasDerivAt (tail f L) (-f s) s :=
  intervalIntegral.integral_hasDerivAt_left (hf.intervalIntegrable s L)
    hf.stronglyMeasurable.stronglyMeasurableAtFilter hf.continuousAt

theorem kernel_deriv (hf : Continuous f) (L s : ℝ) :
    HasDerivAt (kernel f L) (-tail f L s) s := by
  have hm : Continuous (fun t => t * f t) := continuous_id.mul hf
  have h : kernel f L = fun u => tail (fun t => t * f t) L u - u * tail f L u := by
    funext u
    simp only [kernel, tail, sub_mul]
    rw [intervalIntegral.integral_sub (hm.intervalIntegrable u L)
      ((hf.const_mul u).intervalIntegrable u L), intervalIntegral.integral_const_mul]
  rw [h]
  refine ((tail_deriv hm L s).sub ((hasDerivAt_id' s).mul
    (tail_deriv hf L s))).congr_deriv ?_
  ring

theorem kernel_second (hf : Continuous f) (L s : ℝ) :
    HasDerivAt (deriv (kernel f L)) (f s) s := by
  rw [show deriv (kernel f L) = fun u => -tail f L u from
    funext fun u => (kernel_deriv hf L u).deriv]
  exact (tail_deriv hf L s).neg.congr_deriv (neg_neg _)

/-! The local statements also apply to any measured kernel with these derivatives. -/

variable {A θ K J : ℝ → ℝ} {η σ₂ R T : ℝ}

/-- The rate of change of ηA + K + J, expressed through the expansion θ. -/
def rate (η : ℝ) (A θ K J : ℝ → ℝ) (u : ℝ) : ℝ :=
  η * (θ u * A u) + deriv K u + deriv J u

theorem rate_is_slope (hA : HasDerivAt A (θ s * A s) s)
    (hK : DifferentiableAt ℝ K s) (hJ : DifferentiableAt ℝ J s) (η : ℝ) :
    HasDerivAt (fun u => η * A u + K u + J u) (rate η A θ K J s) s :=
  ((hA.const_mul η).add hK.hasDerivAt).add hJ.hasDerivAt

/-- σ₂ denotes the contracted shear squared. R and T are the null contractions.
The added integral J removes the exact optical contribution. -/
theorem corrected_iff (hA : HasDerivAt A (θ s * A s) s) (pos : 0 < A s)
    (ray : HasDerivAt θ (-(θ s ^ 2) / 2 - σ₂ - R) s)
    (hK : HasDerivAt (deriv K) (2 * Real.pi * A s * T) s)
    (hJ : HasDerivAt (deriv J) (η * A s * (σ₂ - θ s ^ 2 / 2)) s) :
    HasDerivAt (rate η A θ K J) 0 s ↔ η * R = 2 * Real.pi * T := by
  have h : HasDerivAt (rate η A θ K J) (A s * (2 * Real.pi * T - η * R)) s := by
    refine (((((ray.mul hA).const_mul η).add hK).add hJ)).congr_deriv ?_
    ring
  constructor
  · intro hz
    exact (sub_eq_zero.mp ((mul_eq_zero.mp (h.unique hz)).resolve_left pos.ne')).symm
  · intro eq
    simpa only [eq, sub_self, mul_zero] using h

/-- Without the added integral even null Einstein data leave an optical residual. -/
theorem uncorrected_residual (hA : HasDerivAt A (θ s * A s) s)
    (ray : HasDerivAt θ (-(θ s ^ 2) / 2 - σ₂ - R) s)
    (hK : HasDerivAt (deriv K) (2 * Real.pi * A s * T) s)
    (ein : η * R = 2 * Real.pi * T) :
    HasDerivAt (fun u => η * (θ u * A u) + deriv K u)
      (η * A s * (θ s ^ 2 / 2 - σ₂)) s := by
  refine (((ray.mul hA).const_mul η).add hK).congr_deriv ?_
  linear_combination -A s * ein

theorem shear_obstruction (hA : HasDerivAt A (θ s * A s) s) (pos : 0 < A s)
    (ray : HasDerivAt θ (-(θ s ^ 2) / 2 - σ₂ - R) s)
    (hK : HasDerivAt (deriv K) (2 * Real.pi * A s * T) s)
    (ein : η * R = 2 * Real.pi * T) (hp : 0 < η)
    (still : θ s = 0) (shear : 0 < σ₂) :
    ¬ HasDerivAt (fun u => η * (θ u * A u) + deriv K u) 0 s := by
  intro h
  have eq := (uncorrected_residual hA ray hK ein).unique h
  rw [still, zero_pow (by decide : 2 ≠ 0), zero_div, zero_sub] at eq
  exact (mul_ne_zero (mul_ne_zero hp.ne' pos.ne') (neg_ne_zero.mpr shear.ne')) eq

/-! From a local derivative test to an affine function on a segment. -/

def AffineOnSegment (F : ℝ → ℝ) (S : Set ℝ) : Prop :=
  ∃ a b : ℝ, ∀ x ∈ S, F x = a + b * x

theorem affine_iff {F V : ℝ → ℝ} {S : Set ℝ} (ho : IsOpen S)
    (hc : IsPreconnected S) (hF : ∀ x ∈ S, HasDerivAt F (V x) x) :
    AffineOnSegment F S ↔ ∀ x ∈ S, HasDerivAt V 0 x := by
  constructor
  · rintro ⟨a, b, h⟩ x hx
    refine (hasDerivAt_const x b).congr_of_eventuallyEq ?_
    filter_upwards [ho.mem_nhds hx] with y hy
    have d : HasDerivAt (fun z => a + b * z) b y :=
      (((hasDerivAt_id' y).const_mul b).const_add a).congr_deriv (mul_one b)
    apply (hF y hy).unique
    refine d.congr_of_eventuallyEq ?_
    filter_upwards [ho.mem_nhds hy] with z hz using h z hz
  · intro h
    obtain ⟨b, hb⟩ := ho.exists_is_const_of_deriv_eq_zero hc
      (show DifferentiableOn ℝ V S from fun x hx =>
        (h x hx).differentiableAt.differentiableWithinAt)
      (fun x hx => (h x hx).deriv)
    have z : ∀ x ∈ S, HasDerivAt (fun u => F u - b * u) 0 x := by
      intro x hx
      refine ((hF x hx).sub ((hasDerivAt_id' x).const_mul b)).congr_deriv ?_
      rw [hb x hx, mul_one, sub_self]
    obtain ⟨a, ha⟩ := ho.exists_is_const_of_deriv_eq_zero hc
      (show DifferentiableOn ℝ (fun u => F u - b * u) S from fun x hx =>
        (z x hx).differentiableAt.differentiableWithinAt)
      (fun x hx => (z x hx).deriv)
    exact ⟨a, b, fun x hx => sub_eq_iff_eq_add.mp (ha x hx)⟩

/-- The functions in the two integrands can be continuous extensions of the
densities on the segment. The optical equations need only hold inside it. -/
theorem segment_iff {S : Set ℝ} (ho : IsOpen S) (hc : IsPreconnected S)
    (A θ shearSq ric stress : ℝ → ℝ) (η L : ℝ)
    (pos : ∀ x ∈ S, 0 < A x)
    (hA : ∀ x ∈ S, HasDerivAt A (θ x * A x) x)
    (ray : ∀ x ∈ S, HasDerivAt θ (-(θ x ^ 2) / 2 - shearSq x - ric x) x)
    (hm : Continuous (fun t => 2 * Real.pi * A t * stress t))
    (hg : Continuous (fun t => η * A t * (shearSq t - θ t ^ 2 / 2))) :
    AffineOnSegment (fun s => η * A s +
      kernel (fun t => 2 * Real.pi * A t * stress t) L s +
      kernel (fun t => η * A t * (shearSq t - θ t ^ 2 / 2)) L s) S ↔
      ∀ x ∈ S, η * ric x = 2 * Real.pi * stress x := by
  rw [affine_iff ho hc (fun x hx => rate_is_slope (hA x hx)
    (kernel_deriv hm L x).differentiableAt (kernel_deriv hg L x).differentiableAt η)]
  exact forall_congr' fun x => forall_congr' fun hx =>
    corrected_iff (hA x hx) (pos x hx) (ray x hx)
      (kernel_second hm L x) (kernel_second hg L x)

/-! For the symmetric vacuum plane wave, the Jacobi propagator is supplied
by Harte and Drivas. We check the obstruction for its determinant. -/

def waveArea (s : ℝ) : ℝ := Real.cosh s * Real.cos s

def waveSlope (s : ℝ) : ℝ := Real.sinh s * Real.cos s + Real.cosh s * -Real.sin s

theorem wave_deriv (s : ℝ) : HasDerivAt waveArea (waveSlope s) s := by
  refine ((Real.hasDerivAt_cosh s).mul (Real.hasDerivAt_cos s)).congr_deriv ?_
  unfold waveSlope
  ring

theorem wave_second (s : ℝ) :
    HasDerivAt waveSlope (-2 * Real.sinh s * Real.sin s) s := by
  refine (((Real.hasDerivAt_sinh s).mul (Real.hasDerivAt_cos s)).add
    ((Real.hasDerivAt_cosh s).mul (Real.hasDerivAt_sin s).neg)).congr_deriv ?_
  simp only [Pi.neg_apply]
  ring

theorem vacuum_wave_not_affine :
    ¬ AffineOnSegment waveArea (Ioo 0 (Real.pi / 2)) := by
  intro h
  have d := (affine_iff isOpen_Ioo isPreconnected_Ioo
    (fun x _ => wave_deriv x)).mp h (Real.pi / 4)
    ⟨by positivity, by linarith [Real.pi_pos]⟩
  have p : 0 < Real.pi / 4 := by positivity
  have a := Real.sinh_pos_iff.mpr p
  have b := Real.sin_pos_of_pos_of_lt_pi p (by linarith [Real.pi_pos])
  have z := (wave_second _).unique d
  exact (mul_ne_zero (mul_ne_zero (by norm_num) a.ne') b.ne') z

#print axioms kernel_second
#print axioms rate_is_slope
#print axioms corrected_iff
#print axioms uncorrected_residual
#print axioms shear_obstruction
#print axioms affine_iff
#print axioms segment_iff
#print axioms vacuum_wave_not_affine

end OpticalBalance
