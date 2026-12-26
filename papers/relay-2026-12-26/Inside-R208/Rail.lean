import Mathlib.Tactic.LinearCombination
import Mathlib.Analysis.SpecialFunctions.Trigonometric.InverseDeriv
import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.Analysis.Complex.Basic
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Comp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Module

namespace Rail
open Real Finset
open scoped ComplexConjugate
noncomputable section

variable {a p : ℝ}

-- Angular wave number, lattice energy and inverse carrier coordinate.
def k (a p : ℝ) := π/2 + arcsin (a*p)
def energy (a θ : ℝ) := (1-cos θ)/a
def momentum (a θ : ℝ) := -cos θ/a
def weight (a θ : ℝ) := √(sin θ/a)
def v (a p : ℝ) := sin (k a p)

theorem cosine (hp : |a*p| ≤ 1/2) : cos (k a p) = -(a*p) := by
  obtain ⟨l,r⟩ := abs_le.mp hp
  rw [k,add_comm,cos_add_pi_div_two,sin_arcsin (by linarith) (by linarith)]

theorem speed (a p : ℝ) : v a p = √(1-(a*p)^2) := by
  rw [v,k,add_comm,sin_add_pi_div_two,cos_arcsin]

theorem energy_range (ha : 0 < a) (θ : ℝ) :
    0 ≤ energy a θ ∧ energy a θ ≤ 2/a := by
  unfold energy
  exact ⟨div_nonneg (sub_nonneg.mpr (cos_le_one θ)) ha.le,
    div_le_div_of_nonneg_right (by linarith [neg_one_le_cos θ]) ha.le⟩

theorem inverse (ha : 0 < a) (hp : |a*p| ≤ 1/2) : momentum a (k a p) = p := by
  rw [momentum,cosine hp,neg_neg,mul_div_cancel_left₀ _ ha.ne']

theorem transport (ha : 0 < a) (hp : |a*p| ≤ 1/2) :
    energy a (k a p) = 1/a+p := by
  rw [energy,cosine hp,sub_neg_eq_add,add_div,mul_div_cancel_left₀ _ ha.ne']

theorem speed_sq (hp : |a*p| ≤ 1/2) : v a p ^ 2 = 1-(a*p)^2 := by
  obtain ⟨l,r⟩ := abs_le.mp hp
  rw [speed,Real.sq_sqrt (by nlinarith : 0 ≤ 1-(a*p)^2)]

theorem band (hp : |a*p| ≤ 1/2) : 1/2 ≤ v a p ∧ v a p ≤ 1 := by
  obtain ⟨l,r⟩ := abs_le.mp hp
  exact ⟨by rw [speed]; apply Real.le_sqrt_of_sq_le; nlinarith, sin_le_one _⟩

theorem velocity_pos (hp : |a*p| ≤ 1/2) : 0 < v a p := by
  linarith [(band hp).1]

theorem delay (hp : |a*p| ≤ 1/2) : 1-v a p ≤ (a*p)^2 := by
  obtain ⟨l,r⟩ := band hp
  nlinarith [speed_sq hp]

theorem carrier_derivative (hp : |a*p| ≤ 1/2) :
    HasDerivAt (k a) (a/v a p) p := by
  obtain ⟨l,r⟩ := abs_le.mp hp
  have arc := Real.hasDerivAt_arcsin (show a*p ≠ -1 by linarith) (by linarith)
  have t := (arc.comp p ((hasDerivAt_id' p).const_mul a)).const_add (π/2)
  rw [speed]
  rw [show a / √(1-(a*p)^2) = 1 / √(1-(a*p)^2) * (a*1) by ring]
  exact t

theorem inverse_derivative (a θ : ℝ) :
    HasDerivAt (momentum a) (sin θ/a) θ := by
  simpa [momentum] using! ((Real.hasDerivAt_cos θ).neg.div_const a)

theorem group_velocity (ha : 0 < a) (θ : ℝ) :
    a * deriv (energy a) θ = sin θ := by
  have h : HasDerivAt (energy a) (sin θ/a) θ := by
    simpa [energy] using! (((Real.hasDerivAt_cos θ).const_sub 1).div_const a)
  rw [h.deriv]
  field_simp

theorem scaled (ha : 0 < a) (hp : |a*p| ≤ 1/2) :
    a / deriv (k a) p = sin (k a p) := by
  rw [(carrier_derivative hp).deriv,div_div_eq_mul_div,mul_div_cancel_left₀ _ ha.ne',v]

theorem derivative_bound (ha : 0 < a) (hp : |a*p| ≤ 1/2) :
    |1-a/deriv (k a) p| ≤ (a*p)^2 := by
  rw [scaled ha hp,abs_of_nonneg (sub_nonneg.mpr (sin_le_one _))]
  exact delay hp

theorem change_of_measure (ha : 0 < a) (hp : |a*p| ≤ 1/2) :
    weight a (k a p)^2 * deriv (k a) p = 1 := by
  have pos : 0 < sin (k a p) := velocity_pos hp
  rw [weight,Real.sq_sqrt (div_pos pos ha).le,(carrier_derivative hp).deriv,v]
  field_simp

theorem velocity_derivative (hp : |a*p| ≤ 1/2) :
    HasDerivAt (v a) (-(a^2*p)/v a p) p := by
  have h := (Real.hasDerivAt_sin (k a p)).comp p (carrier_derivative hp)
  rw [cosine hp,show -(a*p)*(a/v a p) = -(a^2*p)/v a p by ring] at h
  exact h

theorem slope_error (hp : |a*p| ≤ 1/2) :
    |deriv (v a) p / 2| ≤ a^2*|p| := by
  have pos := velocity_pos hp
  rw [(velocity_derivative hp).deriv,show -(a^2*p)/v a p/2 = -(a^2*p)/(v a p*2) by ring,
    abs_div, abs_of_pos (show 0 < v a p*2 by positivity),
    abs_neg,abs_mul,abs_of_nonneg (sq_nonneg a)]
  apply (div_le_iff₀ (by positivity)).mpr
  exact le_mul_of_one_le_right (by positivity) (by linarith [(band hp).1])

theorem weight_derivative (ha : 0 < a) (hp : |a*p| ≤ 1/2) :
    HasDerivAt (weight a)
      (weight a (k a p) * cos (k a p)/(2*v a p)) (k a p) := by
  have pos : 0 < sin (k a p) := velocity_pos hp
  have ht := div_pos pos ha
  have h := ((Real.hasDerivAt_sin (k a p)).div_const a).sqrt ht.ne'
  have sq := (eq_div_iff ha.ne').mp (Real.sq_sqrt ht.le)
  have hs : 0 < √(sin (k a p)/a) := by positivity
  unfold weight v
  rw [show √(sin (k a p)/a) * cos (k a p)/(2*sin (k a p)) =
      (cos (k a p)/a) / (2*√(sin (k a p)/a)) by
        field_simp
        linear_combination cos (k a p)*sq]
  exact h

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

def encode (a : ℝ) (f : ℝ → E) (θ : ℝ) := weight a θ • f (momentum a θ)

theorem normalized (ha : 0 < a) (hp : |a*p| ≤ 1/2) (f : ℝ → E) :
    ‖encode a f (k a p)‖^2 * deriv (k a) p = ‖f p‖^2 := by
  rw [encode,inverse ha hp,norm_smul,Real.norm_eq_abs,mul_pow,sq_abs,
    mul_right_comm,change_of_measure ha hp,one_mul]

-- Exact pushforward of the angular derivative for vector amplitudes.
theorem push {f : ℝ → E} {f' : E}
    (ha : 0 < a) (hp : |a*p| ≤ 1/2) (hf : HasDerivAt f f' p) :
    a • deriv (encode a f) (k a p) = weight a (k a p) •
      (v a p • f' + (deriv (v a) p / 2) • f p) := by
  have hf' : HasDerivAt f f' (momentum a (k a p)) := by rwa [inverse ha hp]
  have c := hf'.scomp (k a p) (inverse_derivative a (k a p))
  have g := (weight_derivative ha hp).smul c
  have pos := velocity_pos hp
  change a • deriv (weight a • (f ∘ momentum a)) (k a p) = _
  rw [g.deriv,Function.comp_apply,inverse ha hp,cosine hp,(velocity_derivative hp).deriv]
  change a • (weight a (k a p) • ((v a p/a) • f') +
      (weight a (k a p)* -(a*p)/(2*v a p)) • f p) = _
  rw [smul_add, smul_add,smul_smul,smul_smul,smul_smul,smul_smul,smul_smul]
  congr 2 <;> field_simp

theorem distortion (hp : |a*p| ≤ 1/2) (x y : E) :
    ‖(v a p • y + (deriv (v a) p / 2) • x)-y‖ ≤
      a^2*(p^2*‖y‖+|p| * ‖x‖) := by
  rw [show v a p • y + (deriv (v a) p / 2) • x-y =
    (v a p-1) • y + (deriv (v a) p / 2) • x by module]
  apply (norm_add_le _ _).trans
  rw [norm_smul,norm_smul,Real.norm_eq_abs,Real.norm_eq_abs,abs_sub_comm,
    abs_of_nonneg (sub_nonneg.mpr (band hp).2)]
  have u := mul_le_mul_of_nonneg_right (delay hp) (norm_nonneg y)
  have b := mul_le_mul_of_nonneg_right (slope_error hp) (norm_nonneg x)
  linarith

theorem encoded_error {f : ℝ → E} {f' : E}
    (ha : 0 < a) (hp : |a*p| ≤ 1/2) (hf : HasDerivAt f f' p) :
    ‖a • deriv (encode a f) (k a p) - weight a (k a p) • f'‖ ≤
      weight a (k a p) * (a^2*(p^2*‖f'‖ + |p| * ‖f p‖)) := by
  have h : 0 ≤ weight a (k a p) := Real.sqrt_nonneg _
  rw [push ha hp hf,← smul_sub,norm_smul,Real.norm_eq_abs,abs_of_nonneg h]
  exact mul_le_mul_of_nonneg_left (distortion hp _ _) h

-- The carrier band lies strictly inside the right-moving branch.
theorem interior (hp : |a*p| ≤ 1/2) : 0 < k a p ∧ k a p < π := by
  have s : 0 < sin (k a p) := velocity_pos hp
  have u := Real.arcsin_le_pi_div_two (a*p)
  have l := Real.neg_pi_div_two_le_arcsin (a*p)
  constructor
  · apply lt_of_le_of_ne (by unfold k; linarith)
    intro h
    rw [← h,sin_zero] at s
    exact lt_irrefl _ s
  · apply lt_of_le_of_ne (by unfold k; linarith)
    intro h
    rw [h,sin_pi] at s
    exact lt_irrefl _ s

theorem injective (ha : 0 < a) :
    Set.InjOn (k a) {p : ℝ | |a*p| ≤ 1/2} := by
  intro x hx y hy eq
  exact (inverse ha hx).symm.trans ((congrArg (momentum a) eq).trans (inverse ha hy))

-- Uniform scalar envelope with a term for a possible time cut.
theorem budget {C B ε : ℝ} (ha : 0 < a) (small : a ≤ 1)
    (pc : 0 ≤ C) (tol : (2*C+B)*√a ≤ ε) :
    C*(a+a^2)+B*√a ≤ ε := by
  have b : a ≤ √a := Real.le_sqrt_of_sq_le (by nlinarith)
  apply le_trans _ tol
  have k : a+a^2 ≤ 2*√a := by nlinarith
  linarith [mul_le_mul_of_nonneg_left k pc]

def phase (x : ℝ) : ℂ := Complex.exp ((x:ℂ)*Complex.I)

theorem phases (x y : ℝ) : phase (x+y) = phase x * phase y := by
  rw [phase,phase,phase,Complex.ofReal_add,add_mul,Complex.exp_add]

theorem neighbors (x θ : ℝ) :
    phase (x-θ) + phase (x+θ) = phase x * (2*(cos θ:ℂ)) := by
  rw [sub_eq_add_neg,phases,phases,← mul_add]
  congr 1
  rw [phase,phase,Complex.exp_ofReal_mul_I,Complex.exp_ofReal_mul_I,cos_neg,sin_neg,
    Complex.ofReal_neg]
  ring

-- Exact stencil on the plane wave. This is pointwise, with no claim
-- that a plane wave has finite norm on the full integer lattice.
theorem stencil (ha : 0 < a) (n : ℤ) (θ : ℝ) :
    (2*phase (n*θ) - phase ((n-1:ℤ)*θ) - phase ((n+1:ℤ)*θ))/(2*(a:ℂ)) =
      (energy a θ:ℂ) * phase (n*θ) := by
  push_cast
  rw [sub_mul,add_mul,one_mul,sub_sub,neighbors,energy]
  push_cast
  have nz : (a:ℂ) ≠ 0 := by exact_mod_cast ha.ne'
  field_simp

theorem all_times (ha : 0 < a) (hp : |a*p| ≤ 1/2) (t : ℝ) :
    phase (-t*energy a (k a p)) = phase (-t/a) * phase (-t*p) := by
  rw [transport ha hp,← phases]
  congr 1
  ring

end
end Rail

#print axioms Rail.cosine
#print axioms Rail.speed
#print axioms Rail.energy_range
#print axioms Rail.inverse
#print axioms Rail.transport
#print axioms Rail.speed_sq
#print axioms Rail.band
#print axioms Rail.velocity_pos
#print axioms Rail.delay
#print axioms Rail.carrier_derivative
#print axioms Rail.inverse_derivative
#print axioms Rail.group_velocity
#print axioms Rail.scaled
#print axioms Rail.derivative_bound
#print axioms Rail.change_of_measure
#print axioms Rail.velocity_derivative
#print axioms Rail.slope_error
#print axioms Rail.weight_derivative
#print axioms Rail.normalized
#print axioms Rail.push
#print axioms Rail.distortion
#print axioms Rail.encoded_error
#print axioms Rail.interior
#print axioms Rail.injective
#print axioms Rail.budget
#print axioms Rail.phases
#print axioms Rail.neighbors
#print axioms Rail.stencil
#print axioms Rail.all_times
