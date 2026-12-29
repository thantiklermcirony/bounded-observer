import Mathlib

/-!
A comparison certificate for a two-coordinate relay. Paths need only be
absolutely continuous on each closed interval away from zero. Velocity
constraints and the adjoint equations are used almost everywhere.

The certificate is conditional. Constructing the physical coordinates
and the weights for a specific relay are separate steps.
-/

namespace Relay365
open Set Filter MeasureTheory
open scoped Topology

noncomputable def energy (f y F Y p r : ℝ → ℝ) (t : ℝ) : ℝ :=
  p t * (F t - f t) + r t * (y t - Y t)

/-- The unit ball lies below the tangent plane at the reference point. -/
theorem supporting_plane {f y d F Y D : ℝ}
    (h : f^2 + y^2 + d^2 ≤ 1) (href : F^2 + Y^2 + D^2 = 1) :
    F * (f-F) + Y * (y-Y) + D * (d-D) ≤ 0 := by
  nlinarith [sq_nonneg (f-F), sq_nonneg (y-Y), sq_nonneg (d-D)]

/-- In the integral construction k = c / D². The homogeneous identity
a p + b r = k D avoids any division at a zero of D. -/
theorem cancellation {f y d F Y D p r a b k u v : ℝ}
    (h : f^2 + y^2 + d^2 ≤ 1) (href : F^2 + Y^2 + D^2 = 1)
    (hp : 0 ≤ p) (hr : 0 ≤ r) (hk : 0 ≤ k)
    (balance : a*p + b*r = k*D)
    (hu : -a*d ≤ u) (hv : v ≤ b*d) :
    -k*F*(F-f) + p*(-a*D-u) + (k*Y*(y-Y) + r*(v-b*D)) ≤ 0 := by
  calc
    _ ≤ k*(F*(f-F) + Y*(y-Y)) + (a*p+b*r)*(d-D) := by
      linarith only [mul_le_mul_of_nonneg_left hu hp, mul_le_mul_of_nonneg_left hv hr]
    _ = k*(F*(f-F) + Y*(y-Y) + D*(d-D)) := by rw [balance]; ring
    _ ≤ 0 := mul_nonpos_of_nonneg_of_nonpos hk (supporting_plane h href)

variable {f y d F Y D p r k : ℝ → ℝ} {a b T : ℝ}

/-- Only the lower velocity bound on f and upper bound on y are needed. -/
structure AtTime (f y d F Y D p r k : ℝ → ℝ) (a b t : ℝ) : Prop where
  ball : f t^2 + y t^2 + d t^2 ≤ 1
  sphere : F t^2 + Y t^2 + D t^2 = 1
  left : 0 ≤ p t
  right : 0 ≤ r t
  rate : 0 ≤ k t
  balance : a*p t + b*r t = k t*D t
  refF : HasDerivAt F (-a*D t) t
  refY : HasDerivAt Y (b*D t) t
  adjP : HasDerivAt p (-k t*F t) t
  adjR : HasDerivAt r (k t*Y t) t
  speedF : ∃ u, HasDerivAt f u t ∧ -a*d t ≤ u
  speedY : ∃ v, HasDerivAt y v t ∧ v ≤ b*d t

theorem derivative_nonpos {t : ℝ} (h : AtTime f y d F Y D p r k a b t) :
    deriv (energy f y F Y p r) t ≤ 0 := by
  obtain ⟨u,fu,hu⟩ := h.speedF
  obtain ⟨v,yv,hv⟩ := h.speedY
  have hd := (h.adjP.mul (h.refF.sub fu)).add (h.adjR.mul (yv.sub h.refY))
  have he : deriv (energy f y F Y p r) t =
      -k t*F t*(F t-f t) + p t*(-a*D t-u) + (k t*Y t*(y t-Y t) + r t*(v-b*D t)) :=
    hd.deriv
  rw [he]
  exact cancellation h.ball h.sphere h.left h.right h.rate h.balance hu hv

def Regular (w : ℝ → ℝ) (T : ℝ) : Prop :=
  ∀ s t : ℝ, 0 < s → s ≤ t → t ≤ T → AbsolutelyContinuousOnInterval w s t

theorem regular_energy (hf : Regular f T) (hy : Regular y T) (hF : Regular F T)
    (hY : Regular Y T) (hp : Regular p T) (hr : Regular r T) :
    Regular (energy f y F Y p r) T := by
  intro s t hs hst ht
  exact ((hp s t hs hst ht).mul ((hF s t hs hst ht).sub (hf s t hs hst ht))).add
    ((hr s t hs hst ht).mul ((hy s t hs hst ht).sub (hY s t hs hst ht)))

/-- The fundamental theorem for absolutely continuous functions handles
the null set where the optimized coordinates need not be differentiable. -/
theorem decreasing (reg : Regular (energy f y F Y p r) T)
    (speed : ∀ᵐ t ∂volume, t ∈ Ioo 0 T → AtTime f y d F Y D p r k a b t) :
    AntitoneOn (energy f y F Y p r) (Ioc 0 T) := by
  intro s hs t ht hst
  rw [← sub_nonpos, ← (reg s t hs.1 hst ht.2).integral_deriv_eq_sub,
    intervalIntegral.integral_of_le hst, ← Measure.restrict_congr_set Ioo_ae_eq_Ioc]
  apply integral_nonpos_of_ae
  rw [EventuallyLE, ae_restrict_iff' measurableSet_Ioo]
  filter_upwards [speed] with x hx hxt
  exact derivative_nonpos (hx ⟨hs.1.trans hxt.1,hxt.2.trans_le ht.2⟩)

/-- A sufficient one-sided boundary condition. The singular weight p may
have a simple pole. The two writer coordinates agree to first order. -/
theorem initial_limit {z w : ℝ}
    (hp : Tendsto (fun t => p t * t) (𝓝[>] 0) (𝓝 z))
    (hr : Tendsto r (𝓝[>] 0) (𝓝 w))
    (hf : F 0 = f 0) (hd : HasDerivWithinAt (F-f) 0 (Ioi 0) 0)
    (hy : y 0 = Y 0) (hc : ContinuousWithinAt (y-Y) (Ioi 0) 0) :
    Tendsto (energy f y F Y p r) (𝓝[>] 0) (𝓝 0) := by
  have hs := (hasDerivWithinAt_iff_tendsto_slope' (show (0:ℝ) ∉ Ioi 0 by simp)).mp hd
  have h0 : Tendsto (y-Y) (𝓝[>] 0) (𝓝 0) := by simpa [hy] using hc.tendsto
  have hlim := (hp.mul hs).add (hr.mul h0)
  rw [mul_zero,mul_zero,add_zero] at hlim
  apply hlim.congr'
  filter_upwards [self_mem_nhdsWithin] with t ht
  have ht' : t ≠ 0 := ne_of_gt (show 0 < t from ht)
  simp only [slope_def_field,Pi.sub_apply,hf,sub_self,sub_zero,energy]
  field_simp

theorem comparison (hT : 0 < T) (reg : Regular (energy f y F Y p r) T)
    (speed : ∀ᵐ t ∂volume, t ∈ Ioo 0 T → AtTime f y d F Y D p r k a b t)
    (initial : Tendsto (energy f y F Y p r) (𝓝[>] 0) (𝓝 0))
    (hp : p T = 0) (hr : r T = 1) :
    y T ≤ Y T := by
  have hb : energy f y F Y p r T ≤ 0 := by
    apply ge_of_tendsto initial
    filter_upwards [Ioc_mem_nhdsGT hT] with s hs
    exact decreasing reg speed hs ⟨hT,le_rfl⟩ hs.2
  simpa [energy,hp,hr,sub_nonpos] using hb

/-- Continuity extends the bound to an endpoint where a weight formula
may cease to apply. -/
theorem endpoint (hT : 0 < T)
    (hy : ContinuousWithinAt y (Iio T) T) (hY : ContinuousWithinAt Y (Iio T) T)
    (hle : ∀ t ∈ Ioo 0 T, y t ≤ Y t) : y T ≤ Y T := by
  apply le_of_tendsto_of_tendsto hy.tendsto hY.tendsto
  filter_upwards [Ioo_mem_nhdsLT hT] with t ht
  exact hle t ht

/-- A tail integral encodes p directly and 1-r on the reader side. -/
noncomputable def tail (g : ℝ → ℝ) (T t : ℝ) := ∫ s in t..T, g s

theorem tail_nonnegative {g : ℝ → ℝ} {t : ℝ} (ht : t ≤ T)
    (hg : ∀ x ∈ Icc t T, 0 ≤ g x) : 0 ≤ tail g T t :=
  intervalIntegral.integral_nonneg ht hg

theorem tail_regular {g : ℝ → ℝ}
    (hg : ∀ s ∈ Ioc 0 T, IntervalIntegrable g volume s T) :
    Regular (tail g T) T := by
  intro s t hs hst ht
  have hac := ((hg s ⟨hs,hst.trans ht⟩).absolutelyContinuousOnInterval_intervalIntegral
    (c := T) (by simp)).neg
  have heq : tail g T = -(fun t => ∫ x in T..t, g x) := by
    funext t
    exact intervalIntegral.integral_symm _ _
  rw [heq]
  apply hac.mono
  rw [uIcc_of_le hst,uIcc_of_le (hst.trans ht)]
  exact Icc_subset_Icc le_rfl ht

theorem tail_derivative {g : ℝ → ℝ} {t : ℝ} (ht : t ∈ Ioo 0 T)
    (hi : IntervalIntegrable g volume t T) (hc : ContinuousOn g (Ioo 0 T)) :
    HasDerivAt (tail g T) (-g t) t :=
  intervalIntegral.integral_hasDerivAt_left hi
    (hc.stronglyMeasurableAtFilter isOpen_Ioo t ht) (hc.continuousAt (isOpen_Ioo.mem_nhds ht))

/-- Direct construction of the homogeneous balance from D' and the tail
integrals. The terminal normalization is c = b D(T). -/
theorem balance_of_integrals {s c : ℝ} (hs : s ≤ T)
    (hc : c = b*D T) (hk : ∀ x ∈ Icc s T, k x = c / D x ^ 2)
    (hD : ∀ x ∈ Icc s T, D x ≠ 0)
    (hd : ∀ x ∈ Icc s T, HasDerivAt D (a*F x - b*Y x) x)
    (hi : IntervalIntegrable (fun x => k x * F x) volume s T)
    (hj : IntervalIntegrable (fun x => k x * Y x) volume s T) :
    a * tail (fun x => k x * F x) T s + b * (1-tail (fun x => k x * Y x) T s)
      = k s * D s := by
  have hder : ∀ x ∈ uIcc s T, HasDerivAt (fun z => -c / D z)
      (a * (k x * F x) - b * (k x * Y x)) x := by
    rw [uIcc_of_le hs]
    intro x hx
    have hn := hD x hx
    rw [hk x hx]
    convert (hasDerivAt_const x (-c)).fun_div (hd x hx) hn using 1
    ring
  have he := intervalIntegral.integral_eq_sub_of_hasDerivAt
    (f' := fun x => a * (k x * F x) - b * (k x * Y x))
    hder ((hi.const_mul a).sub (hj.const_mul b))
  rw [intervalIntegral.integral_sub (hi.const_mul a) (hj.const_mul b),
      intervalIntegral.integral_const_mul,intervalIntegral.integral_const_mul] at he
  have hT : -c / D T = -b := by
    rw [hc,neg_div,mul_div_cancel_right₀ _ (hD T ⟨hs,le_rfl⟩)]
  have h0 : k s * D s = c / D s := by
    have hn := hD s ⟨le_rfl,hs⟩
    rw [hk s ⟨le_rfl,hs⟩]
    field_simp
  rw [hT,neg_div] at he
  unfold tail
  rw [h0]
  linarith only [he]

/-- At the origin, positive writer slope of D and a finite limit for r
force the correct pole order for p via the balance. -/
theorem pole_limit {w c : ℝ} (ha : 0 < a) (hT : 0 < T)
    (h0 : D 0 = 0) (hd : HasDerivWithinAt D a (Ioi 0) 0)
    (hr : Tendsto r (𝓝[>] 0) (𝓝 w))
    (hb : ∀ t ∈ Ioo 0 T, a*p t + b*r t = c / D t) :
    Tendsto (fun t => p t * t) (𝓝[>] 0) (𝓝 ((c/a)/a)) := by
  have hs := (hasDerivWithinAt_iff_tendsto_slope' (show (0:ℝ) ∉ Ioi 0 by simp)).mp hd
  have hid : Tendsto (fun t : ℝ => t) (𝓝[>] 0) (𝓝 0) := tendsto_nhdsWithin_of_tendsto_nhds tendsto_id
  have hlim := (((tendsto_const_nhds (x := c)).div hs ha.ne').sub
    ((hr.const_mul b).mul hid)).div_const a
  rw [mul_zero,sub_zero] at hlim
  apply hlim.congr'
  filter_upwards [Ioo_mem_nhdsGT hT] with t ht
  change (c / slope D 0 t - b * r t * t) / a = p t * t
  simp only [slope_def_field,h0,sub_zero,div_div_eq_mul_div]
  rw [mul_comm c, mul_div_assoc, ← hb t ht]
  field_simp
  ring

#print axioms tail_nonnegative
#print axioms tail_regular
#print axioms tail_derivative
#print axioms balance_of_integrals
#print axioms pole_limit
#print axioms supporting_plane
#print axioms cancellation
#print axioms derivative_nonpos
#print axioms regular_energy
#print axioms decreasing
#print axioms initial_limit
#print axioms comparison
#print axioms endpoint

end Relay365
