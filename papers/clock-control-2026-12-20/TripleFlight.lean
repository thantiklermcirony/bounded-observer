import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Slope
import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.FieldSimp

/- One component of the energy current along a momentum ray.
The derivative of the energy and the rest test are separate inputs. -/
namespace TripleFlight
open Filter
open scoped Topology

theorem zero_at_rest (J : ℝ → ℝ) (h : ∀ p, 2 * J p + J (-2*p) = 0) :
    J 0 = 0 := by
  have hx := h 0
  rw [mul_zero] at hx
  linarith

theorem quarter (J : ℝ → ℝ) (h : ∀ p, 2 * J p + J (-2*p) = 0) (p : ℝ) :
    J (p/4) = J p / 4 := by
  have a := h (p/4)
  have b := h (-2*(p/4))
  rw [show (-2:ℝ)*(-2*(p/4)) = p by ring] at b
  linarith

theorem quarter_iterates (J : ℝ → ℝ) (h : ∀ p, 2 * J p + J (-2*p) = 0)
    (p : ℝ) (n : ℕ) : J ((1/4:ℝ)^n * p) = (1/4:ℝ)^n * J p := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ, show (1/4:ℝ)^n * (1/4) * p = ((1/4:ℝ)^n * p)/4 by ring,
        quarter J h, ih]
    ring

theorem ray_current (J : ℝ → ℝ) (k : ℝ) (h : ∀ p, 2 * J p + J (-2*p) = 0)
    (d : HasDerivAt J k 0) (p : ℝ) : J p = k * p := by
  have hz := zero_at_rest J h
  by_cases hp : p = 0
  · simp [hp, hz]
  let u := fun n : ℕ => (1/4:ℝ)^n * p
  have ht : Tendsto u atTop (𝓝 (0:ℝ)) := by
    simpa [u] using
      (tendsto_pow_atTop_nhds_zero_of_lt_one (r := (1/4:ℝ))
        (by norm_num) (by norm_num)).mul_const p
  have hne : Tendsto u atTop (𝓝[≠] (0:ℝ)) :=
    tendsto_nhdsWithin_iff.mpr ⟨ht,
      (Eventually.of_forall fun n => show u n ≠ 0 from
        mul_ne_zero (pow_ne_zero _ (by norm_num)) hp)⟩
  have hg := (hasDerivAt_iff_tendsto_slope_zero.mp d).comp hne
  have ht' : Tendsto (fun _ : ℕ => J p / p) atTop (𝓝 k) := by
    refine hg.congr (fun n => ?_)
    simp only [Function.comp_apply, zero_add, hz, sub_zero, smul_eq_mul, u,
      quarter_iterates J h]
    have hpow : (1/4:ℝ)^n ≠ 0 := pow_ne_zero _ (by norm_num)
    field_simp
  exact (div_eq_iff hp).mp (tendsto_nhds_unique tendsto_const_nhds ht')

theorem ray_shell (E v J : ℝ → ℝ) (k : ℝ)
    (de : ∀ p, HasDerivAt E (v p) p) (dj : HasDerivAt J k 0)
    (flux : ∀ p, J p = E p * v p) (rest : ∀ p, 2 * J p + J (-2*p) = 0)
    (p : ℝ) : E p ^ 2 = E 0 ^ 2 + k * p ^ 2 := by
  let f := fun t => E t * E t - k * (t * t)
  have df (t : ℝ) : HasDerivAt f 0 t := by
    have h := ((de t).mul (de t)).fun_sub
      (((hasDerivAt_id' t).mul (hasDerivAt_id' t)).const_mul k)
    have hj := ray_current J k rest dj t
    rw [flux] at hj
    convert h using 1
    linarith
  have heq : f p = f 0 := isOpen_univ.is_const_of_deriv_eq_zero isPreconnected_univ
    (fun t _ => (df t).differentiableAt.differentiableWithinAt)
    (fun t _ => (df t).deriv) (Set.mem_univ _) (Set.mem_univ _)
  dsimp [f] at heq
  linarith

theorem common_current (a b c : ℝ) (h : 2*a+c=0) (g : 2*b+c=0) : a=b := by
  linarith

theorem finite_witness {ι : Type*} [Fintype ι] [Nonempty ι]
    (J : ι → ℝ) (s : ι → ι) :
    ∃ x, ∀ y, |J y| ≤ |2*J x + J (s x)| := by
  classical
  obtain ⟨x, _, hx⟩ := Finset.exists_max_image Finset.univ (fun y => |J y|)
    Finset.univ_nonempty
  refine ⟨x, fun y => le_trans (hx y (Finset.mem_univ _)) ?_⟩
  have hm : |J (s x)| ≤ |J x| := hx (s x) (Finset.mem_univ _)
  have h := abs_sub (2*J x + J (s x)) (J (s x))
  rw [add_sub_cancel_right,abs_mul,abs_of_pos (show (0:ℝ)<2 by norm_num)] at h
  linarith

theorem finite_stationary {ι : Type*} [Fintype ι] [Nonempty ι]
    (J : ι → ℝ) (s : ι → ι) (h : ∀ x, 2*J x + J (s x) = 0)
    (y : ι) : J y = 0 := by
  obtain ⟨x, hx⟩ := finite_witness J s
  have hy := hx y
  rw [h x, abs_zero] at hy
  exact abs_nonpos_iff.mp hy

theorem uncertainty_step (j k r e : ℝ) (h : |2*k+j| ≤ e) :
    |j-r| ≤ e + 2*|k+r/2| := by
  have ht := abs_sub (2*k+j) (2*(k+r/2))
  rw [show 2*k+j-2*(k+r/2) = j-r by ring, abs_mul,
      abs_of_pos (show (0:ℝ)<2 by norm_num)] at ht
  linarith


/-- Twice the instantaneous change of a symmetrically assigned local energy,
with the scalar i suppressed. H and X need not commute. -/
theorem energy_commutator {A : Type*} [Ring A] (H X : A) :
    H * (H * X + X * H) - (H * X + X * H) * H =
    H^2 * X - X * H^2 := by noncomm_ring

theorem link_flux {A : Type*} [Ring A] (H D : A) :
    (H + D)^2 - H^2 = H * D + D * H + D^2 := by noncomm_ring

theorem finite_accuracy (J : ℝ → ℝ) (k p e : ℝ) (n : ℕ)
    (htest : ∀ i : ℕ, i < n →
      |2 * J ((-1/2:ℝ)^(i+1)*p) + J ((-1/2:ℝ)^i*p)| ≤ e) :
    |J p-k*p| ≤ ((2:ℝ)^n-1)*e +
      (2:ℝ)^n * |J ((-1/2:ℝ)^n*p)-k*((-1/2:ℝ)^n*p)| := by
  induction n with
  | zero => simp
  | succ n ih =>
    have h := ih (fun i hi => htest i (Nat.lt_succ_of_lt hi))
    have z := uncertainty_step (J ((-1/2:ℝ)^n*p)) (J ((-1/2:ℝ)^(n+1)*p))
      (k*((-1/2:ℝ)^n*p)) e (htest n (Nat.lt_succ_self _))
    rw [show J ((-1/2:ℝ)^(n+1)*p) + k*((-1/2:ℝ)^n*p)/2 =
      J ((-1/2:ℝ)^(n+1)*p)-k*((-1/2:ℝ)^(n+1)*p) by rw [pow_succ]; ring] at z
    rw [pow_succ (2:ℝ)]
    linarith [mul_le_mul_of_nonneg_left z (show (0:ℝ) ≤ 2^n by positivity)]

end TripleFlight
