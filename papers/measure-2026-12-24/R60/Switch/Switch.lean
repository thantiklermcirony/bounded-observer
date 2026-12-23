import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
R60. The stress response, the mode-kernel estimates and the classical
growth laws are hypotheses. Theorems below handle the remaining scalar
limits, cost and noise identity, and two block cancellation calculations.
No operator-valued distribution or Einstein equation is formalized.
-/
noncomputable section
open Filter Topology
namespace ReadWork

/-- Summing the two mean-square columns and the identical low-frequency
terms. r₁,r₂ are coefficients of the symmetrized mixed moments. -/
theorem columns (q₁ q₂ r₁ r₂ p₁ p₂ H k : ℝ) (hH : H ≠ 0) :
    (q₁ + H*r₁ + H^2*p₁ + k/2) + (q₂ + H*r₂ + H^2*p₂ + k/2)
      = H^2 * (p₁+p₂+k/H^2) + H*(r₁+r₂) + (q₁+q₂) := by
  field_simp
  ring

section General
variable {I : Type*} {l : Filter I} {H C d f r δ : I → ℝ}
variable {c g w a b k : ℝ}

/-- A vanishing numerator divided by any eventually positive lower
bounded function. No convergence of the denominator is required. -/
theorem relative_zero (hc : 0 < c) (hC : ∀ᶠ i in l, c ≤ C i)
    (hr : Tendsto r l (𝓝 0)) :
    Tendsto (fun i => r i/C i) l (𝓝 0) := by
  refine Metric.tendsto_nhds.mpr fun ε he => ?_
  filter_upwards [hC, Metric.tendsto_nhds.mp hr (ε*c) (mul_pos he hc)] with i hi hi'
  have hx := hc.trans_le hi
  rw [Real.dist_eq, sub_zero] at hi' ⊢
  rw [abs_div, abs_of_pos hx]
  exact (div_lt_iff₀ hx).mpr (hi'.trans_le (mul_le_mul_of_nonneg_left hi he.le))

/-- A response error controlled by an inverse clock and an independent
vanishing term. -/
theorem clock_error (hH : Tendsto H l atTop) (hδ : Tendsto δ l (𝓝 0))
    (hf : ∀ᶠ i in l, |f i-w| ≤ a/H i + δ i) :
    Tendsto f l (𝓝 w) := by
  have hz : Tendsto (fun i => a/H i + δ i) l (𝓝 0) := by
    simpa using ((tendsto_const_nhds (x := a)).div_atTop hH).add hδ
  refine Metric.tendsto_nhds.mpr fun ε he => ?_
  filter_upwards [hf, hz.eventually (gt_mem_nhds he)] with i hi he'
  rw [Real.dist_eq]
  exact hi.trans_lt he'

/-- A first-order error on the sum of the two constant columns becomes
a small *relative* error even if C diverges. -/
theorem column_ratio (hc : 0 < c) (hC : ∀ᶠ i in l, c ≤ C i)
    (hH : Tendsto H l atTop)
    (hd : ∀ᶠ i in l, |d i - H i^2 * C i| ≤ k * H i) :
    Tendsto (fun i => d i/(H i^2 * C i)) l (𝓝 1) := by
  apply clock_error (a := k/c) hH (tendsto_const_nhds (x := (0:ℝ)))
  filter_upwards [hC,hH.eventually (eventually_gt_atTop 0),hd] with i hi hh he
  have hx := hc.trans_le hi
  have hp : 0 < H i^2 * C i := by positivity
  rw [add_zero, div_sub_one hp.ne', abs_div, abs_of_pos hp]
  have hk : 0 ≤ k := nonneg_of_mul_nonneg_left ((abs_nonneg _).trans he) hh
  calc
    _ ≤ k * H i/(H i^2 * C i) := div_le_div_of_nonneg_right he hp.le
    _ = k/C i/H i := by field_simp
    _ ≤ _ := div_le_div_of_nonneg_right (div_le_div_of_nonneg_left hk hc hi) hh.le

/-- Main limit. d is the sum of constant-column weights, f the normalized
response per column and r the total additive error. The fixed angle gain
g is positive. The term δ permits independent chart convergence. -/
theorem normalized_work (hg : 0 < g) (hc : 0 < c) (hC : ∀ᶠ i in l, c ≤ C i)
    (hH : Tendsto H l atTop)
    (hd : ∀ᶠ i in l, |d i - H i^2 * C i| ≤ k * H i)
    (hδ : Tendsto δ l (𝓝 0))
    (hf : ∀ᶠ i in l, |f i-w| ≤ a/H i + δ i)
    (hr : ∀ᶠ i in l, |r i| ≤ b/H i) :
    Tendsto (fun i => ((g/H i)^2 * d i * f i + r i)/(g^2*C i)) l (𝓝 w) := by
  have hr' : Tendsto r l (𝓝 0) := by
    apply clock_error (a := b) hH (tendsto_const_nhds (x := (0:ℝ)))
    simpa using hr
  have hr'' := (relative_zero hc hC hr').div_const (g^2)
  have hmain := ((column_ratio hc hC hH hd).mul (clock_error hH hδ hf)).add hr''
  rw [one_mul, zero_div, add_zero] at hmain
  apply hmain.congr'
  filter_upwards [hC,hH.eventually (eventually_gt_atTop 0)] with i hi hh
  have hx := hc.trans_le hi
  change d i/(H i^2*C i)*f i + r i/C i/g^2 =
    ((g/H i)^2*d i*f i+r i)/(g^2*C i)
  field_simp

/-- Given the normalized limit, pass to any scale at which the coefficient
C has a positive finite leading constant. Use scale 1 for the loop. -/
theorem transfer {D scale : I → ℝ} (hg : 0 < g) (hc : 0 < c)
    (hD : Tendsto (fun i => D i/(g^2*C i)) l (𝓝 w))
    (hscale : Tendsto (fun i => C i*scale i) l (𝓝 c)) :
    Tendsto (fun i => D i*scale i) l (𝓝 (g^2*c*w)) := by
  have h := (hscale.const_mul (g^2)).mul hD
  apply h.congr'
  filter_upwards [hscale.eventually_const_lt hc] with i hi
  have hci : C i ≠ 0 := left_ne_zero_of_mul hi.ne'
  change g^2*(C i*scale i)*(D i/(g^2*C i)) = D i*scale i
  field_simp

end General

section Geometry
variable {T g w η : ℝ} {A D : ℝ → ℝ}

/-- The minimum scale of the momentum second moment is supplied by the
probe in Work. The increasing logarithm and winding scale are explicit. -/
def clock (T t : ℝ) := Real.log (t/T)
def weight (T η p : ℝ) (A : ℝ → ℝ) (t : ℝ) :=
  p + η*A t/(Real.pi*t*(clock T t)^2)

theorem clock_top (hT : 0 < T) :
    Tendsto (clock T) atTop atTop :=
  Real.tendsto_log_atTop.comp (Tendsto.atTop_div_const hT tendsto_id)

theorem weight_floor {p : ℝ} (hp : 5*η/8 ≤ p) (he : 0 < η)
    (hA : ∀ᶠ t in atTop, 0 ≤ A t) :
    ∀ᶠ t in atTop, 5*η/8 ≤ weight T η p A t := by
  filter_upwards [hA,eventually_gt_atTop 0] with t ha ht
  exact hp.trans (le_add_of_nonneg_right (by positivity))

theorem clock_sq_over_time (hT : 0 < T) :
    Tendsto (fun t => (clock T t)^2/t) atTop (𝓝 0) := by
  have h := (Real.tendsto_pow_log_div_mul_add_atTop T 0 2 hT.ne').comp
    (Tendsto.atTop_div_const hT tendsto_id)
  simpa [Function.comp_def, clock, mul_div_cancel₀ _ hT.ne'] using h

/-- A(t)/t tends to a finite constant in the loop case. -/
theorem loop_weight {α : ℝ} (hT : 0 < T) (η p : ℝ)
    (hA : Tendsto (fun t => A t/t) atTop (𝓝 α)) :
    Tendsto (weight T η p A) atTop (𝓝 p) := by
  have h := ((hA.const_mul η).div_const Real.pi).div_atTop
    ((clock_top hT).atTop_mul_atTop₀ (clock_top hT))
  have h' := (tendsto_const_nhds (x := p)).add h
  rw [add_zero] at h'
  apply h'.congr'
  filter_upwards [eventually_gt_atTop 0,(clock_top hT).eventually (eventually_gt_atTop 0)]
    with t ht hh
  change p + η*(A t/t)/Real.pi/(clock T t*clock T t) = weight T η p A t
  unfold weight
  field_simp

/-- A(t)/t² tends to 1/4 for winding. -/
theorem winding_weight (hT : 0 < T) (η p : ℝ)
    (hA : Tendsto (fun t => A t/t^2) atTop (𝓝 (1/4))) :
    Tendsto (fun t => weight T η p A t*((clock T t)^2/t)) atTop
      (𝓝 (η/(4*Real.pi))) := by
  have h := ((clock_sq_over_time hT).const_mul p).add ((hA.const_mul η).div_const Real.pi)
  rw [show p*0+η*(1/4)/Real.pi=η/(4*Real.pi) by ring] at h
  apply h.congr'
  filter_upwards [eventually_gt_atTop 0,(clock_top hT).eventually (eventually_gt_atTop 0)]
    with t ht hh
  unfold weight
  field_simp

/-- The same normalized work equation yields the finite loop limit. -/
theorem loop_work {p α : ℝ} (hT : 0 < T) (hg : 0 < g) (hp : 0 < p)
    (hA : Tendsto (fun t => A t/t) atTop (𝓝 α))
    (hD : Tendsto (fun t => D t/(g^2*weight T η p A t)) atTop (𝓝 w)) :
    Tendsto D atTop (𝓝 (g^2*p*w)) := by
  have hw : Tendsto (fun t => weight T η p A t * 1) atTop (𝓝 p) := by
    simpa using loop_weight hT η p hA
  simpa using transfer hg hp hD hw

/-- The winding asymptote and divergence. D is this protocol's extra
field energy. The proof uses positivity of its leading shape energy. -/
theorem winding_work {p : ℝ} (hT : 0 < T) (hg : 0 < g) (he : 0 < η) (hw : 0 < w)
    (hA : Tendsto (fun t => A t/t^2) atTop (𝓝 (1/4)))
    (hD : Tendsto (fun t => D t/(g^2*weight T η p A t)) atTop (𝓝 w)) :
    Tendsto (fun t => D t*((clock T t)^2/t)) atTop (𝓝 (g^2*(η/(4*Real.pi))*w)) ∧
    Tendsto D atTop atTop := by
  have h := transfer hg (by positivity) hD (winding_weight hT η p hA)
  refine ⟨h, tendsto_atTop.2 fun b => ?_⟩
  have hs := (clock_sq_over_time hT).const_mul b
  rw [mul_zero] at hs
  have hdiff := h.sub hs
  rw [sub_zero] at hdiff
  filter_upwards [hdiff.eventually_const_lt (show 0 < g^2*(η/(4*Real.pi))*w by positivity),
    eventually_gt_atTop 0,(clock_top hT).eventually (eventually_gt_atTop 0)] with t ht ht' hh
  exact (lt_of_mul_lt_mul_right (sub_pos.mp ht)
    (by positivity : 0 ≤ (clock T t)^2/t)).le

end Geometry

/-- Turning a fixed mixed moment r and position second moment q into
the first-order bound needed by column_ratio. -/
theorem finite_moments {H : ℝ} (hH : 1 ≤ H) (c r q : ℝ) :
    |(H^2*c + H*r + q) - H^2*c| ≤ (|r|+|q|)*H := by
  rw [show H^2*c+H*r+q-H^2*c = H*r+q by ring]
  have hp : 0 ≤ H := by linarith
  apply (abs_add_le _ _).trans
  rw [abs_mul,abs_of_nonneg hp]
  nlinarith [mul_le_mul_of_nonneg_left hH (abs_nonneg q)]

/-- Product for the two-cube detector family, including the contribution
of the probe momentum noise in c. This is a statement about this read. -/
theorem gain_noise {g : ℝ} (hg : 0 < g) (c w η I : ℝ) :
    (g^2*c*w)*(η*I/(8*g^2)) = c*w*η*I/8 := by
  field_simp

theorem product_floor {g c w η I : ℝ} (hg : 0 < g) (he : 0 < η) (hi : 0 ≤ I)
    (hc : 5*η/8 ≤ c) (hw : 1 ≤ w) :
    5*η^2*I/64 ≤ (g^2*c*w)*(η*I/(8*g^2)) := by
  rw [gain_noise hg]
  have hc' : 0 ≤ c := le_trans (by positivity) hc
  have hcw := hc.trans (le_mul_of_one_le_right hc' hw)
  calc
    _ = (5*η/8)*η*I/8 := by ring
    _ ≤ _ := div_le_div_of_nonneg_right
      (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right hcw he.le) hi) (by norm_num)

/-- Uniform target rotation preserves every stress bilinear in derivative
directions (x,y) and (u,v). -/
theorem homogeneous {c s : ℝ} (h : c^2+s^2 = 1) (x y u v : ℝ) :
    (c*x-s*y)*(c*u-s*v)+(s*x+c*y)*(s*u+c*v) = x*u+y*v := by
  calc
    _ = (c^2+s^2)*(x*u+y*v) := by ring
    _ = _ := by rw [h, one_mul]

/-- Spatially varying rotation leaves a square term and a mixed term.
A constant input has x=y=0, so the square term remains. -/
theorem edge {c s : ℝ} (h : c^2+s^2 = 1) (x y u v d : ℝ) :
    (c*x-s*y-d*(s*u+c*v))^2 + (s*x+c*y+d*(c*u-s*v))^2 - (x^2+y^2)
      = d^2*(u^2+v^2) + 2*d*(y*u-x*v) := by
  have he := homogeneous h (x-d*v) (y+d*u) (x-d*v) (y+d*u)
  linarith only [he]

theorem plateau_jump (θ : ℝ) :
    (Real.cos θ-1)^2+(Real.sin θ)^2 = 4*Real.sin (θ/2)^2 := by
  have he : Real.cos θ = 1-2*Real.sin (θ/2)^2 := by
    rw [← Real.cos_two_mul_eq_one_sub]
    congr 1
    ring
  linarith only [he, Real.sin_sq_add_cos_sq θ]

theorem full_exchange :
    4*Real.sin ((Real.pi/2)/2)^2 = 2 := by
  rw [← plateau_jump, Real.cos_pi_div_two, Real.sin_pi_div_two]
  norm_num

/-- The scalar 2 × 2 case of U Σ U† = Σ in the sign basis.
The diagonal covariance corrections are quadratic in the off-diagonal
entries. The upper off-diagonal correction contains exactly one. -/
theorem vacuum_blocks {a b c d : ℂ}
    (hp : a*star a - b*star b = 1)
    (hm : c*star c - d*star d = -1)
    (ho : a*star c - b*star d = 0) :
    a*star a + b*star b - 1 = 2*b*star b ∧
    c*star c + d*star d - 1 = 2*c*star c ∧
    a*star c + b*star d = 2*b*star d := by
  refine ⟨?_, ?_, ?_⟩
  · rw [show a*star a = 1 + b*star b from sub_eq_iff_eq_add.mp hp]; ring
  · have h : d*star d = c*star c + 1 := by
      rw [sub_eq_iff_eq_add.mp hm]
      ring
    rw [h]
    ring
  · rw [sub_eq_zero.mp ho]; ring


#print axioms columns
#print axioms relative_zero
#print axioms clock_error
#print axioms column_ratio
#print axioms normalized_work
#print axioms transfer
#print axioms clock_top
#print axioms weight_floor
#print axioms clock_sq_over_time
#print axioms loop_weight
#print axioms winding_weight
#print axioms loop_work
#print axioms winding_work
#print axioms finite_moments
#print axioms gain_noise
#print axioms product_floor
#print axioms homogeneous
#print axioms edge
#print axioms plateau_jump
#print axioms full_exchange
#print axioms vacuum_blocks

end ReadWork
end
