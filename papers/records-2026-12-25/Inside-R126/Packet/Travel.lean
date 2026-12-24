import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.Analysis.Complex.RealDeriv
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum

namespace Travel
open Real intervalIntegral Set MeasureTheory
noncomputable section

/- Independent variable is the positive scale coordinate. The input phase and 
   characteristic coordinate are supplied with their derivative laws.
   All equalities below are pointwise on a smooth eigenchannel. -/

def wave (θ : ℝ → ℝ) (x : ℝ) : ℂ := Complex.exp (-(θ x : ℂ) * Complex.I)
def slowness (b : ℝ) (v : ℝ → ℝ) (x : ℝ) := b / v x
def gain (b : ℝ) (v : ℝ → ℝ) (x : ℝ) := √(slowness b v x)
def delay (y : ℝ → ℝ) (b t x : ℝ) := y x - b*t
def packet (θ A y : ℝ → ℝ) (F : ℝ → ℂ) (b t x : ℝ) : ℂ :=
  wave θ x * ((A x : ℂ) * F (delay y b t x))

variable {v dv θ y A dA β : ℝ → ℝ} {F dF : ℝ → ℂ}
variable {P x b t : ℝ}

theorem slowness_deriv (hv : HasDerivAt v (dv x) x) (s : 0 < v x) (b : ℝ) :
    HasDerivAt (slowness b v) (-b * dv x / v x ^ 2) x := by
  convert! (hasDerivAt_const x b).div hv s.ne' using 1
  ring

theorem gain_transport (hv : HasDerivAt v (dv x) x) (s : 0 < v x) (hp : 0 < b) :
    HasDerivAt (gain b v) (-(dv x * gain b v x) / (2*v x)) x := by
  have p : 0 < slowness b v x := div_pos hp s
  have z : 0 < √(slowness b v x) := Real.sqrt_pos.mpr p
  have g := Real.sq_sqrt p.le
  convert! (slowness_deriv hv s b).sqrt p.ne' using 1
  unfold gain
  change (√(slowness b v x))^2 = b / v x at g
  field_simp at g ⊢
  linear_combination -dv x * g

theorem carrier_deriv (hθ : HasDerivAt θ (2*P*v x) x) :
    HasDerivAt (wave θ) (wave θ x * (-(↑(2*P*v x)) * Complex.I)) x :=
  (hθ.ofReal_comp.neg.mul_const Complex.I).cexp

theorem scale_shift (hy : HasDerivAt y (β x) x)
    (hf : HasDerivAt F (dF (delay y b t x)) (delay y b t x)) :
    HasDerivAt (fun a => F (delay y b t a))
      ((β x : ℂ) * dF (delay y b t x)) x := by
  have h : HasDerivAt (delay y b t) (β x) x := hy.sub_const _
  simpa only [Complex.real_smul, Function.comp_def] using hf.scomp x h

theorem time_deriv (θ A : ℝ → ℝ)
    (hf : HasDerivAt F (dF (delay y b t x)) (delay y b t x)) :
    HasDerivAt (fun l => packet θ A y F b l x)
      (wave θ x * ((A x : ℂ) * (-↑b * dF (delay y b t x)))) t := by
  have h : HasDerivAt (fun l => delay y b l x) (-b) t := by
    convert! ((hasDerivAt_id' t).const_mul b).const_sub (y x) using 1
    ring
  have d := ((hf.scomp t h).const_mul (A x : ℂ)).const_mul (wave θ x)
  simpa only [Complex.real_smul, Complex.ofReal_neg, Function.comp_def, packet] using d

def env (A y : ℝ → ℝ) (F : ℝ → ℂ) (b t x : ℝ) : ℂ :=
  (A x : ℂ) * F (delay y b t x)
def env1 (A dA β y : ℝ → ℝ) (F dF : ℝ → ℂ) (b t x : ℝ) : ℂ :=
  (dA x : ℂ) * F (delay y b t x) + (A x : ℂ) * ((β x : ℂ) * dF (delay y b t x))

theorem env_deriv (ha : HasDerivAt A (dA x) x) (hy : HasDerivAt y (β x) x)
    (hf : HasDerivAt F (dF (delay y b t x)) (delay y b t x)) :
    HasDerivAt (env A y F b t) (env1 A dA β y F dF b t x) x :=
  ha.ofReal_comp.fun_mul (scale_shift hy hf)

def remainder (a da dda r dr : ℝ) (f df ddf : ℂ) :=
  (dda : ℂ) * f + (2*(da : ℂ)*r + (a : ℂ)*dr)*df + (a : ℂ)*r^2*ddf

theorem env_second {dda dr : ℝ} {ddf : ℂ}
    (ha : HasDerivAt A (dA x) x) (haa : HasDerivAt dA dda x)
    (hy : HasDerivAt y (β x) x) (hr : HasDerivAt β dr x)
    (hf : HasDerivAt F (dF (delay y b t x)) (delay y b t x))
    (hff : HasDerivAt dF ddf (delay y b t x)) :
    HasDerivAt (env1 A dA β y F dF b t)
      (remainder (A x) (dA x) dda (β x) dr (F (delay y b t x)) (dF (delay y b t x)) ddf) x := by
  have df' : HasDerivAt (fun z => dF (delay y b t z)) ((β x : ℂ) * ddf) x := by
    have h : HasDerivAt (delay y b t) (β x) x := hy.sub_const _
    simpa only [Complex.real_smul, Function.comp_def] using hff.scomp x h
  have f := (haa.ofReal_comp.fun_mul (scale_shift hy hf)).add
    (ha.ofReal_comp.fun_mul (hr.ofReal_comp.fun_mul df'))
  convert! f using 1
  unfold remainder
  ring

def wave1 (θ v : ℝ → ℝ) (P x : ℝ) : ℂ :=
  wave θ x * (-(↑(2*P*v x)) * Complex.I)

theorem carrier_second (hθ : HasDerivAt θ (2*P*v x) x) (hv : HasDerivAt v (dv x) x) :
    HasDerivAt (wave1 θ v P)
      (wave θ x * (-(↑(2*P*dv x)) * Complex.I - (↑(2*P*v x))^2)) x := by
  have h := (carrier_deriv hθ).fun_mul (((hv.const_mul (2*P)).ofReal_comp.neg).mul_const Complex.I)
  convert! h using 1
  simp only [Pi.neg_apply]
  ring_nf
  rw [Complex.I_sq]
  ring

def packet1 (θ v A dA β y : ℝ → ℝ) (F dF : ℝ → ℂ) (P b t x : ℝ) : ℂ :=
  wave1 θ v P x * env A y F b t x + wave θ x * env1 A dA β y F dF b t x

theorem scale_deriv (hθ : HasDerivAt θ (2*P*v x) x)
    (ha : HasDerivAt A (dA x) x) (hy : HasDerivAt y (β x) x)
    (hf : HasDerivAt F (dF (delay y b t x)) (delay y b t x)) :
    HasDerivAt (packet θ A y F b t) (packet1 θ v A dA β y F dF P b t x) x :=
  (carrier_deriv hθ).fun_mul (env_deriv ha hy hf)

theorem transport_identity {p s ds a da r c : ℝ} (w f df dd : ℂ)
    (ga : 2*s*da + ds*a = 0) (gb : s*r = c) :
    4*(p:ℂ) * Complex.I * (w * ((a : ℂ) * (-↑c * df))) -
        4*(p:ℂ)^2*(s:ℂ)^2*(w*((a:ℂ)*f)) + w*dd =
      w * (-(↑(2*p*ds)) * Complex.I - (↑(2*p*s))^2) * ((a:ℂ)*f)
      + w * (-(↑(2*p*s)) * Complex.I) * ((da:ℂ)*f + a*((r:ℂ)*df))
      + (w * (-(↑(2*p*s)) * Complex.I) * ((da:ℂ)*f + a*((r:ℂ)*df)) + w * dd) := by
  have g₁ : 2 * (s:ℂ) * da + (ds:ℂ)*a = 0 := by exact_mod_cast ga
  have g₂ : (s:ℂ) * r = c := by exact_mod_cast gb
  push_cast
  linear_combination (2*(p:ℂ)*Complex.I*w*f) * g₁ +
    (4*(p:ℂ)*Complex.I*w*(a:ℂ)*df) * g₂

/- Equivalently, (∂²ₐ + 4P²v² − 4Pi∂ₜ) packet = wave · remainder.
   No expansion of the phase in powers of a small load is used. -/
theorem moving_packet {dda dr : ℝ} {ddf : ℂ}
    (hθ : HasDerivAt θ (2*P*v x) x) (hv : HasDerivAt v (dv x) x)
    (ha : HasDerivAt A (dA x) x) (haa : HasDerivAt dA dda x)
    (hy : HasDerivAt y (β x) x) (hr : HasDerivAt β dr x)
    (hf : HasDerivAt F (dF (delay y b t x)) (delay y b t x))
    (hff : HasDerivAt dF ddf (delay y b t x))
    (ga : 2*v x*dA x + dv x*A x = 0) (gb : v x*β x = b) :
    HasDerivAt (packet1 θ v A dA β y F dF P b t)
      (4*(P:ℂ)*Complex.I*deriv (fun l => packet θ A y F b l x) t -
       4*(P:ℂ)^2*(v x:ℂ)^2*packet θ A y F b t x +
       wave θ x * remainder (A x) (dA x) dda (β x) dr
        (F (delay y b t x)) (dF (delay y b t x)) ddf) x := by
  have g := ((carrier_second hθ hv).fun_mul (env_deriv ha hy hf)).add
    ((carrier_deriv hθ).fun_mul (env_second ha haa hy hr hf hff))
  rw [(time_deriv θ A hf).deriv]
  convert! g using 1
  exact transport_identity _ _ _ _ ga gb

theorem transport_laws (hv : HasDerivAt v (dv x) x) (s : 0 < v x) (hp : 0 < b) :
    2*v x * deriv (gain b v) x + dv x * gain b v x = 0 ∧
    v x * slowness b v x = b := by
  rw [(gain_transport hv s hp).deriv, slowness]
  constructor
  · field_simp
    ring
  · field_simp


/- Differentiating the transport factor twice gives the three coefficients
   appearing in the residual norm estimate. -/
def dgain (b : ℝ) (v dv : ℝ → ℝ) (z : ℝ) :=
  -(dv z * gain b v z) / (2*v z)

theorem gain_second {ddv : ℝ}
    (hv : HasDerivAt v (dv x) x) (hvv : HasDerivAt dv ddv x)
    (s : 0 < v x) (hp : 0 < b) :
    HasDerivAt (dgain b v dv)
      ((3 * dv x ^ 2 / (4 * v x ^ 2) - ddv / (2*v x)) * gain b v x) x := by
  have d := ((hvv.fun_mul (gain_transport hv s hp)).neg).div
      (hv.const_mul 2) (show 2 * v x ≠ 0 by positivity)
  convert! d using 1
  simp only [Pi.neg_apply]
  field_simp
  ring

theorem load_derivatives {ddv : ℝ}
    (hv : HasDerivAt v (dv x) x) (hvv : HasDerivAt dv ddv x) :
    HasDerivAt (fun z => v z ^ 2) (2 * v x * dv x) x ∧
    HasDerivAt (fun z => 2 * v z * dv z) (2 * (dv x)^2 + 2 * v x * ddv) x := by
  constructor
  · convert! hv.pow 2 using 1
    norm_num
  · convert! (hv.const_mul 2).fun_mul hvv using 1
    ring

theorem second_load_coeff {s ds dds g dg ddg : ℝ}
    (pos : 0 < s) (val : g = s^2) (first : dg = 2*s*ds)
    (second : ddg = 2*ds^2 + 2*s*dds) :
    3 * ds^2 / (4*s^2) - dds / (2*s) =
    -ddg / (4*g) + 5*dg^2 / (16*g^2) := by
  rw [val, first, second]
  field_simp
  ring

theorem first_load_coeff {g dg : ℝ} (b : ℝ) (pos : 0 < v x)
    (val : g = v x^2) (first : dg = 2*v x*dv x) :
    2 * dgain b v dv x * slowness b v x +
    gain b v x * (-b * dv x / v x ^ 2) =
      -(slowness b v x * dg / g) * gain b v x := by
  rw [val, first]
  unfold dgain slowness
  field_simp
  ring

theorem residual_norm {a da dda r dr c d : ℝ} (f df ddf : ℂ)
    (g : dda = c*a) (g' : 2*da*r + a*dr = d*a) :
    ‖remainder a da dda r dr f df ddf‖ ≤
      |c| * ‖(a : ℂ) * f‖ + |d| * ‖(a : ℂ) * df‖ + r^2 * ‖(a : ℂ) * ddf‖ := by
  have z : remainder a da dda r dr f df ddf =
      (c:ℂ) * ((a:ℂ)*f) + (d:ℂ) * ((a:ℂ)*df) + (r:ℂ)^2 * ((a:ℂ)*ddf) := by
    have h : 2*(da:ℂ)*r + (a:ℂ)*dr = (d:ℂ)*a := by exact_mod_cast g'
    unfold remainder
    rw [g, Complex.ofReal_mul, h]
    ring
  rw [z]
  apply (norm_add_le _ _).trans
  apply add_le_add ((norm_add_le _ _).trans _) _
  · simp only [norm_mul, Complex.norm_real, Real.norm_eq_abs, le_refl]
  · simp only [norm_mul, norm_pow, Complex.norm_real, Real.norm_eq_abs, sq_abs, le_refl]

/- Squared norms of translated channels telescope between gates. -/
def density (f : ℝ → ℂ) (a : ℝ) := ‖f a‖^2
def mass (f : ℝ → ℂ) (a : ℝ) := ∫ s in Iic a, density f s
def shifted (F : ℝ → ℂ) (d : ℝ) (a : ℝ) := F (a+d)

theorem mass_shift (f : ℝ → ℂ) (d r : ℝ) :
    mass (shifted f d) r = mass f (r+d) := by
  have eq : (fun x => x+d) ⁻¹' Iic (r+d) = Iic r := by
    ext x
    simp
  unfold mass
  rw [← (measurePreserving_add_right volume d).setIntegral_preimage_emb
    (measurableEmbedding_addRight d) (density f) (Iic (r+d)), eq]
  rfl

theorem wave_norm (θ : ℝ → ℝ) (a : ℝ) : ‖wave θ a‖ = 1 := by
  unfold wave
  rw [← Complex.ofReal_neg, Complex.norm_exp_ofReal_mul_I]

theorem packet_density (θ A y : ℝ → ℝ) (F : ℝ → ℂ) (b t x : ℝ) :
    density (packet θ A y F b t) x = density F (delay y b t x) * A x ^ 2 := by
  unfold density packet
  rw [norm_mul, wave_norm, one_mul, norm_mul, Complex.norm_real,
      Real.norm_eq_abs, mul_pow, sq_abs, mul_comm]

theorem mass_deriv (hf : Continuous F) (hi : Integrable (density F)) (a : ℝ) :
    HasDerivAt (mass F) (density F a) a := by
  have hc : Continuous (density F) := hf.norm.pow 2
  have d := integral_hasDerivAt_right (hc.intervalIntegrable a a)
    (hc.stronglyMeasurableAtFilter _ _) hc.continuousAt
  have eq : (fun z => ∫ s in a..z, density F s) = fun z => mass F z - mass F a := by
    ext z
    exact (integral_Iic_sub_Iic hi.integrableOn hi.integrableOn).symm
  rw [eq] at d
  simpa only [sub_add_cancel] using d.add_const (mass F a)

theorem mass_interval {l r u w δ : ℝ} (θ : ℝ → ℝ)
    (hf : Continuous F) (hi : Integrable (density F))
    (ha : ContinuousOn A (uIcc l r))
    (hy : ∀ z ∈ uIcc l r, HasDerivAt y (A z ^ 2) z)
    (hin : delay y b t l = u) (hout : delay y b t r = w + δ) :
    (∫ a in l..r, density (packet θ A y F b t) a) =
      mass (shifted F δ) w - mass F u := by
  have hd (a : ℝ) (h : a ∈ uIcc l r) : HasDerivAt (delay y b t) (A a^2) a :=
    (hy a h).sub_const _
  have cy : ContinuousOn (delay y b t) (uIcc l r) :=
    fun z hz => (hd z hz).continuousAt.continuousWithinAt
  have cf : Continuous (density F) := hf.norm.pow 2
  have d := integral_eq_sub_of_hasDerivAt
    (fun a h => (mass_deriv hf hi (delay y b t a)).comp a (hd a h))
    ((cf.comp_continuousOn cy).mul (ha.pow 2)).intervalIntegrable
  simp only [Function.comp_apply, hin, hout] at d
  simp only [packet_density, mass_shift]
  exact d

variable {ι : Type*}

theorem mass_mixing (s : Finset ι) (f g : ι → ℝ → ℂ)
    (hf : ∀ i ∈ s, Integrable (density (f i)))
    (hg : ∀ i ∈ s, Integrable (density (g i)))
    (unitary : ∀ z, ∑ i ∈ s, density (f i) z = ∑ i ∈ s, density (g i) z) (a : ℝ) :
    ∑ i ∈ s, mass (f i) a = ∑ i ∈ s, mass (g i) a := by
  unfold mass
  rw [← MeasureTheory.integral_finsetSum s (f := fun i => density (f i))
       (fun i hi => (hf i hi).integrableOn),
      ← MeasureTheory.integral_finsetSum s (f := fun i => density (g i))
       (fun i hi => (hg i hi).integrableOn)]
  exact congrArg (fun w : ℝ → ℝ => ∫ z in Iic a, w z) (funext unitary)

theorem gate_chain (s : Finset ι) (n : ℕ) (f g : ℕ → ι → ℝ → ℂ)
    (edge : ℕ → ℝ) (q : ℕ → ι → ℝ)
    (segments : ∀ j < n, ∀ i ∈ s, q j i =
      mass (g j i) (edge (j+1)) - mass (f j i) (edge j))
    (mix : ∀ j < n, ∑ i ∈ s, mass (g j i) (edge (j+1)) =
      ∑ i ∈ s, mass (f (j+1) i) (edge (j+1))) :
    ∑ j ∈ Finset.range n, ∑ i ∈ s, q j i =
      (∑ i ∈ s, mass (f n i) (edge n)) - ∑ i ∈ s, mass (f 0 i) (edge 0) := by
  rw [← Finset.sum_range_sub (fun j => ∑ i ∈ s, mass (f j i) (edge j)) n]
  apply Finset.sum_congr rfl
  intro j hj
  have hj' := Finset.mem_range.mp hj
  rw [← mix j hj', ← Finset.sum_sub_distrib]
  exact Finset.sum_congr rfl (segments j hj')

/- The interaction-picture estimate only needs differentiability of the
   propagator on the instantaneous test vector. No bounded generator or
   operator-norm differentiability is assumed. -/
section
open Filter Topology
variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

theorem strong_product (U : ℝ → E →ₗᵢ[ℝ] E) (u : ℝ → E) {z du g : E}
    (strong : ∀ w, ContinuousAt (fun r => U r w) t)
    (hu : HasDerivAt u du t)
    (fixed : HasDerivAt (fun r => U r (u t)) g t)
    (sum : U t du + g = z) :
    HasDerivAt (fun r => U r (u r)) z t := by
  have h : Tendsto (fun r => U r (slope u t r - du)) (𝓝[≠] t) (𝓝 0) := by
    rw [tendsto_zero_iff_norm_tendsto_zero]
    simp only [LinearIsometry.norm_map]
    exact tendsto_zero_iff_norm_tendsto_zero.mp (hu.tendsto_slope.sub_const du |>.trans
      (by simp))
  have k : Tendsto (fun r => U r du) (𝓝[≠] t) (𝓝 (U t du)) :=
    (strong du).continuousWithinAt
  have d := (h.add k).add fixed.tendsto_slope
  rw [zero_add, sum] at d
  rw [hasDerivAt_iff_tendsto_slope]
  convert! d using 1
  ext r
  simp only [slope_def_module, map_sub, map_smul, sub_add_cancel, ← smul_add,
      sub_add_sub_cancel]

theorem interaction_bound (U : ℝ → E →ₗᵢ[ℝ] E) (u du c : ℝ → E)
    {D M : ℝ} (hD : 0 ≤ D)
    (strong : ∀ w, Continuous (fun r => U r w))
    (smooth : ∀ r ∈ Icc 0 D, HasDerivAt u (du r) r)
    (fixed : ∀ r ∈ Icc 0 D,
      HasDerivAt (fun l => U l (u r)) (U r (c r)) r)
    (res : ∀ r ∈ Icc 0 D, ‖du r + c r‖ ≤ M) :
    ‖U D (u D) - U 0 (u 0)‖ ≤ M * D := by
  have d (r : ℝ) (hr : r ∈ Icc 0 D) :
      HasDerivWithinAt (fun l => U l (u l)) (U r (du r + c r)) (Icc 0 D) r :=
    (strong_product U u (fun w => (strong w).continuousAt)
       (smooth r hr) (fixed r hr) (map_add (U r) _ _).symm).hasDerivWithinAt
  have m := Convex.norm_image_sub_le_of_norm_hasDerivWithin_le d
    (fun r hr => by rw [LinearIsometry.norm_map]; exact res r hr)
    (convex_Icc _ _) (left_mem_Icc.mpr hD) (right_mem_Icc.mpr hD)
  rwa [sub_zero, Real.norm_eq_abs, abs_of_nonneg hD] at m

theorem duhamel (U : ℝ → E →ₗᵢ[ℝ] E) (u du c : ℝ → E)
    {D M e : ℝ} {v₀ vD : E} (hD : 0 ≤ D)
    (strong : ∀ w, Continuous (fun r => U r w))
    (smooth : ∀ r ∈ Icc 0 D, HasDerivAt u (du r) r)
    (fixed : ∀ r ∈ Icc 0 D,
      HasDerivAt (fun l => U l (u r)) (U r (c r)) r)
    (res : ∀ r ∈ Icc 0 D, ‖du r + c r‖ ≤ M)
    (exactSol : U D vD = U 0 v₀) (initial : ‖u 0 - v₀‖ ≤ e) :
    ‖u D - vD‖ ≤ M * D + e := by
  rw [← (U D).norm_map, map_sub, exactSol]
  apply (norm_sub_le_norm_sub_add_norm_sub _ (U 0 (u 0)) _).trans
  refine add_le_add (interaction_bound U u du c hD strong smooth fixed res) ?_
  rwa [← map_sub, LinearIsometry.norm_map]

omit [NormedSpace ℝ E] in
theorem event_bound (R : E → E) (contract : ∀ u v, ‖R u - R v‖ ≤ ‖u-v‖)
    (r0 : R 0 = 0) {u v : E} {e : ℝ} (hu : ‖u‖ ≤ 1) (hv : ‖v‖ ≤ 1)
    (h : ‖u-v‖ ≤ e) : |‖R u‖^2 - ‖R v‖^2| ≤ 2 * e := by
  have a := contract u 0
  have b := contract v 0
  simp only [r0, sub_zero] at a b
  rw [sq_sub_sq, abs_mul, abs_of_nonneg (add_nonneg (norm_nonneg _) (norm_nonneg _))]
  exact mul_le_mul (by linarith) ((abs_norm_sub_norm_le _ _).trans ((contract _ _).trans h))
    (abs_nonneg _) (by norm_num)

omit [NormedSpace ℝ E] in
theorem wrong_answer (R : E → E) (contract : ∀ u v, ‖R u - R v‖ ≤ ‖u-v‖)
    {u v : E} {e : ℝ} (h : ‖u-v‖ ≤ e) (ideal : R v = 0) : ‖R u‖^2 ≤ e^2 := by
  have p := (contract u v).trans h
  rw [ideal, sub_zero] at p
  exact pow_le_pow_left₀ (norm_nonneg _) p _
end

/- Current sign for the positive second derivative in the material-time
   Hamiltonian, outside the nontrivial controls. -/
section
open ComplexConjugate
variable {f g : ℝ → ℂ} {df ddf : ℂ}

def current (c : ℝ) (f g : ℝ → ℂ) (r : ℝ) :=
  -2*c * (conj (f r) * g r).im

theorem star_deriv (h : HasDerivAt f df x) :
    HasDerivAt (fun z => conj (f z)) (conj df) x :=
  Complex.conjCLE.toContinuousLinearMap.hasFDerivAt.comp_hasDerivAt _ h

theorem probability_rate (hf : HasDerivAt f df x) :
    HasDerivAt (density f) (2*(conj (f x)*df).re) x := by
  have h := Complex.reCLM.hasFDerivAt.comp_hasDerivAt x (hf.fun_mul (star_deriv hf))
  have eq : density f = fun z => (f z * conj (f z)).re := by
    ext z
    rw [density, Complex.mul_conj, Complex.ofReal_re, Complex.normSq_eq_norm_sq]
  rw [eq]
  convert! h using 1
  simp only [Complex.reCLM_apply, Complex.add_re, Complex.mul_re,
      Complex.conj_re, Complex.conj_im]
  ring

theorem current_rate (hg : HasDerivAt f (g x) x) (hgg : HasDerivAt g ddf x)
    (c : ℝ) :
    HasDerivAt (current c f g) (-2*c * (conj (f x)*ddf).im) x := by
  have h := Complex.imCLM.hasFDerivAt.comp_hasDerivAt x ((star_deriv hg).fun_mul hgg)
  convert! h.const_mul (-2*c) using 1
  simp only [Complex.imCLM_apply, Complex.add_im, Complex.mul_im,
      Complex.conj_re, Complex.conj_im]
  ring

theorem continuity (ψ : ℝ → ℝ → ℂ) (c V : ℝ)
    (ha : HasDerivAt (ψ t) (g x) x) (haa : HasDerivAt g ddf x)
    (ht : HasDerivAt (fun r => ψ r x)
      (-Complex.I * ((c:ℂ)*ddf + (V:ℂ)*ψ t x)) t) :
    deriv (density (fun r => ψ r x)) t + deriv (current c (ψ t) g) x = 0 := by
  rw [(probability_rate ht).deriv, (current_rate ha haa c).deriv]
  simp only [Complex.add_re, Complex.add_im, Complex.mul_re, Complex.mul_im,
    Complex.conj_re, Complex.conj_im, Complex.ofReal_re, Complex.ofReal_im,
    Complex.neg_re, Complex.neg_im, Complex.I_re, Complex.I_im]
  ring

theorem net_crossing {massRight flux : ℝ → ℝ} {D : ℝ} (hD : 0 ≤ D)
    (hd : ∀ r ∈ Icc 0 D, HasDerivAt massRight (flux r) r)
    (hint : IntervalIntegrable flux volume 0 D) :
    ∫ r in (0:ℝ)..D, flux r = massRight D - massRight 0 := by
  apply integral_eq_sub_of_hasDerivAt _ hint
  rw [uIcc_of_le hD]
  exact hd
end

end
end Travel

#print axioms Travel.slowness_deriv
#print axioms Travel.gain_transport
#print axioms Travel.carrier_deriv
#print axioms Travel.scale_shift
#print axioms Travel.time_deriv
#print axioms Travel.env_deriv
#print axioms Travel.env_second
#print axioms Travel.carrier_second
#print axioms Travel.scale_deriv
#print axioms Travel.transport_identity
#print axioms Travel.moving_packet
#print axioms Travel.transport_laws
#print axioms Travel.gain_second
#print axioms Travel.load_derivatives
#print axioms Travel.second_load_coeff
#print axioms Travel.first_load_coeff
#print axioms Travel.residual_norm
#print axioms Travel.mass_shift
#print axioms Travel.wave_norm
#print axioms Travel.packet_density
#print axioms Travel.mass_deriv
#print axioms Travel.mass_interval
#print axioms Travel.mass_mixing
#print axioms Travel.gate_chain
#print axioms Travel.strong_product
#print axioms Travel.interaction_bound
#print axioms Travel.duhamel
#print axioms Travel.event_bound
#print axioms Travel.wrong_answer
#print axioms Travel.star_deriv
#print axioms Travel.probability_rate
#print axioms Travel.current_rate
#print axioms Travel.continuity
#print axioms Travel.net_crossing
