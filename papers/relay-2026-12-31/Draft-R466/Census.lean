import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.Convex.SpecificFunctions.Deriv
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

/-! R466. Single-tick spectral errors, interpolation and stopping.
The probability model and spectral decomposition are in the accompanying paper. -/
noncomputable section
namespace Census466

open Real

theorem tick_loss (x : ℝ) :
    0 ≤ x^2 - sin x ^ 2 ∧ x^2 - sin x ^ 2 ≤ x^4 / 3 := by
  have hs : sin x ^ 2 ≤ x^2 := Real.sin_sq_le_sq
  refine ⟨sub_nonneg.mpr hs, ?_⟩
  have h : |x + sin x| ≤ 2 * |x| := by
    have k : |sin x| ≤ |x| := Real.abs_sin_le_abs
    linarith [abs_add_le x (sin x)]
  calc
    x^2 - sin x ^ 2 ≤ |(x - sin x) * (x + sin x)| := by
      rw [mul_comm (x - sin x), ← sq_sub_sq]
      exact le_abs_self _
    _ = |x - sin x| * |x + sin x| := abs_mul _ _
    _ ≤ |x|^3 / 6 * (2 * |x|) :=
      mul_le_mul (Real.abs_sub_sin_le x) h (abs_nonneg _) (by positivity)
    _ = x^4 / 3 := by
      rw [show |x|^3 / 6 * (2 * |x|) = (|x|^2)^2/3 by ring, sq_abs]
      ring

theorem translation_loss (x : ℝ) :
    0 ≤ x^2 - 4 * sin (x/2)^2 ∧ x^2 - 4 * sin (x/2)^2 ≤ x^4 / 12 := by
  obtain ⟨a,b⟩ := tick_loss (x/2)
  constructor <;> linarith

def coeff (x y z : ℝ) := ((x+y)^2 - z^2)/4

theorem coefficient_range (x y z : ℝ) (hu : x^2 + y^2 + z^2 = 1) :
    -(1/4 : ℝ) ≤ coeff x y z ∧ coeff x y z ≤ 1/2 := by
  unfold coeff
  constructor <;> nlinarith [sq_nonneg (x+y), sq_nonneg (x-y),
    sq_nonneg x, sq_nonneg y, sq_nonneg z]

theorem six_trace (a b c : ℝ) :
    (a+b)^2 + (a-b)^2 + (a+c)^2 + (a-c)^2 + (b+c)^2 + (b-c)^2 =
    4*(a^2+b^2+c^2) := by ring

theorem six_reconstruct (x y z a b c : ℝ) :
    coeff x y z*(a+b)^2 + coeff x (-y) z*(a-b)^2 +
    coeff x z y*(a+c)^2 + coeff x (-z) y*(a-c)^2 +
    coeff y z x*(b+c)^2 + coeff y (-z) x*(b-c)^2 =
    (x*a+y*b+z*c)^2 := by unfold coeff; ring

theorem stop_interval {ι : Type} (s : Finset ι) (w e : ι → ℝ) (D : ℝ)
    (hw : ∀ i ∈ s, -(1/4 : ℝ) ≤ w i ∧ w i ≤ 1/2)
    (he : ∀ i ∈ s, 0 ≤ e i) (ht : ∑ i ∈ s, e i ≤ 4*D) :
    |(∑ i ∈ s, w i * e i) - D/2| ≤ 3*D/2 := by
  have lo : ∑ i ∈ s, -(1/4 : ℝ) * e i ≤ ∑ i ∈ s, w i * e i :=
    Finset.sum_le_sum fun i hi => mul_le_mul_of_nonneg_right (hw i hi).1 (he i hi)
  have up : ∑ i ∈ s, w i * e i ≤ ∑ i ∈ s, (1/2 : ℝ) * e i :=
    Finset.sum_le_sum fun i hi => mul_le_mul_of_nonneg_right (hw i hi).2 (he i hi)
  rw [← Finset.mul_sum] at lo up
  exact abs_le.mpr ⟨by linarith, by linarith⟩

theorem stopping_slack (U L a r d eps : ℝ) (hU : U-L ≤ eps/6)
    (ha : L-a ≤ eps/6) (hr : 3*d*r ≤ eps/4) (hp : 0 < eps) :
    U-a+3*d*r < 2*eps/3 := by linarith

theorem first_hit_bound (t T d β : ℝ) (hd : 0 < d) (h : 2*t*T < β*d) :
    T * (2*t/d) < β := by
  rw [← mul_div_assoc, div_lt_iff₀ hd]
  linarith

theorem radius_bound (r B t T d β : ℝ) (hB : r^2*t ≤ B)
    (hL : β*d ≤ 2*t*T) (hT : 0 ≤ T) (h : 0 < β*d) :
    r^2 ≤ 2*B*T/(β*d) := by
  apply (le_div_iff₀ h).mpr
  calc
    _ ≤ r^2 * (2*t*T) := mul_le_mul_of_nonneg_left hL (sq_nonneg r)
    _ = 2*(r^2*t)*T := by ring
    _ ≤ 2*B*T := mul_le_mul_of_nonneg_right (by linarith) hT

theorem hidden_repair (g a m x : ℝ) (hm : m ≠ 0) :
    a*x^2 + (g-a)/m^2*(m*x)^2 = g*x^2 := by field_simp; ring

theorem tent_product (a b c : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c)
    (ua : a ≤ 1) (ub : b ≤ 1) (uc : c ≤ 1) :
    0 ≤ a*b*c ∧ a*b*c ≤ 1 ∧ 1-a*b*c ≤ (1-a)+(1-b)+(1-c) := by
  have ab : a*b ≤ 1 := by nlinarith
  refine ⟨by positivity, by nlinarith, ?_⟩
  have k : 1-a*b ≤ (1-a)+(1-b) := by nlinarith
  have m : 1-a*b*c ≤ (1-a*b)+(1-c) := by nlinarith
  linarith

theorem trace_interval (x y z ρ Δ : ℝ)
    (hm : |x-y| ≤ ρ) (hl : 0 ≤ z-x) (hu : z-x ≤ Δ) :
    |z-(y+Δ/2)| ≤ ρ+Δ/2 := by
  obtain ⟨a,b⟩ := abs_le.mp hm
  exact abs_le.mpr ⟨by linarith,by linarith⟩

theorem completion_bound (a t s m d : ℝ) (h : a ≤ m) (hd : 0 ≤ d)
    (hs : d*m ≤ t+s) : d*a-t ≤ s := by
  linarith [mul_le_mul_of_nonneg_left h hd]

theorem equality_cap (u B η : ℝ) (hu : u ≤ B) (he : η ≤ 1) :
    (1-η)*u + η*B ≤ B := by nlinarith

open Set

def response (x : ℝ) := sin (√x) ^ 2

theorem response_deriv {x : ℝ} (hx : 0 < x) :
    HasDerivAt response (slope sin 0 (2 * √x)) x := by
  have h := ((Real.hasDerivAt_sqrt hx.ne').sin.pow 2)
  convert h using 1
  · rfl
  rw [slope_def_field, Real.sin_zero, sub_zero, sub_zero, Real.sin_two_mul]
  norm_num
  ring

theorem response_concave : ConcaveOn ℝ (Icc 0 ((π/2)^2)) response := by
  have ht : ∀ x ∈ Ioo (0:ℝ) ((π/2)^2), 2 * √x ∈ Icc (0:ℝ) π \ {(0:ℝ)} := by
    intro x hx
    have h := sqrt_le_sqrt hx.2.le
    rw [sqrt_sq (by positivity)] at h
    have ha := Real.sqrt_pos.mpr hx.1
    exact ⟨⟨by linarith,by linarith⟩, by simpa using (show 2*√x ≠ 0 by positivity)⟩
  apply AntitoneOn.concaveOn_of_deriv (convex_Icc _ _)
  · exact ((Real.continuous_sin.comp Real.continuous_sqrt).pow 2).continuousOn
  · rw [interior_Icc]
    intro x hx
    exact (response_deriv hx.1).differentiableAt.differentiableWithinAt
  · rw [interior_Icc]
    intro x hx y hy hxy
    rw [(response_deriv hx.1).deriv, (response_deriv hy.1).deriv]
    exact (strictConcaveOn_sin_Icc.concaveOn.slope_anti
      (show (0:ℝ) ∈ Icc 0 π from ⟨le_rfl, pi_pos.le⟩))
      (ht x hx) (ht y hy) (by linarith [sqrt_le_sqrt hxy])

theorem fair_pair (x y : ℝ) (hx : x ∈ Icc (0:ℝ) ((π/2)^2))
    (hy : y ∈ Icc (0:ℝ) ((π/2)^2)) :
    (response x + response y)/2 ≤ response ((x+y)/2) := by
  have h := response_concave.2 hx hy (show (0:ℝ) ≤ 1/2 by norm_num)
    (show (0:ℝ) ≤ 1/2 by norm_num) (by norm_num)
  simp only [smul_eq_mul] at h
  rw [show (x+y)/2 = 1/2*x+1/2*y by ring]
  linarith

theorem response_increases (x y : ℝ) (hxy : x ≤ y)
    (hy : y ≤ (π/2)^2) : response x ≤ response y := by
  have h := Real.sqrt_le_sqrt hy
  rw [Real.sqrt_sq (by positivity)] at h
  have hl := Real.sqrt_le_sqrt hxy
  have k := Real.sin_le_sin_of_le_of_le_pi_div_two
    (show -(π/2) ≤ √x by linarith [Real.sqrt_nonneg x, Real.pi_pos]) h hl
  have pos := Real.sin_nonneg_of_nonneg_of_le_pi (Real.sqrt_nonneg x)
    (by linarith [Real.pi_pos])
  unfold response
  exact pow_le_pow_left₀ pos k 2

theorem trial_envelope (x y h : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (hh : h = 3*π/16) (hbudget : x+y ≤ 9/5*h^2) :
    (response x + response y)/2 ≤ response (9/10*h^2) := by
  have hb : 9/5*h^2 ≤ (π/2)^2 := by rw [hh]; nlinarith [sq_nonneg π]
  have i := fair_pair x y ⟨hx, by linarith⟩ ⟨hy, by linarith⟩
  exact i.trans (response_increases _ _ (by linarith)
    (by linarith [sq_nonneg h]))

theorem strict_gap_at_equality (L s ε η : ℝ) (hL : 0 < L)
    (he : 0 < η) (hs : 2*ε ≤ s) :
    2*ε < s + η*L := by linarith [mul_pos he hL]

theorem two_alternatives (a b c ε α δ : ℝ) (t : ℝ)
    (hstop : t ≤ a+b) (ha : a ≤ c+δ) (hc : c ≤ α)
    (hb : b ≤ ε+δ) (he : ε ≤ α) : t ≤ 2*α+2*δ := by linarith

end Census466

#print axioms Census466.tick_loss
#print axioms Census466.translation_loss
#print axioms Census466.coefficient_range
#print axioms Census466.six_trace
#print axioms Census466.six_reconstruct
#print axioms Census466.stop_interval
#print axioms Census466.stopping_slack
#print axioms Census466.first_hit_bound
#print axioms Census466.radius_bound
#print axioms Census466.hidden_repair
#print axioms Census466.tent_product
#print axioms Census466.trace_interval
#print axioms Census466.completion_bound
#print axioms Census466.equality_cap
#print axioms Census466.response_deriv
#print axioms Census466.response_concave
#print axioms Census466.fair_pair
#print axioms Census466.response_increases
#print axioms Census466.trial_envelope
#print axioms Census466.strict_gap_at_equality
#print axioms Census466.two_alternatives
