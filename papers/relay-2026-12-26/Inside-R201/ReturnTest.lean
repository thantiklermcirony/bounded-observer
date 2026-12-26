import Mathlib.Analysis.Analytic.IsolatedZeros
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.Complex.Trigonometric
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
open Filter Topology
open Complex

noncomputable section
namespace ReturnTest

def energy (m b : ℝ) (z : ℂ) : ℂ :=
  m * exp (b * z) * ((exp z + exp (-z)) / 2)
def momentum (m b : ℝ) (z : ℂ) : ℂ :=
  m * exp (b * z) * ((exp (-z) - exp z) / 2)
def RealRoots (D : ℂ → ℂ → ℂ) : Prop := ∀ e p, D e p = 0 → p.im = 0 → e.im = 0

theorem propagate {f : ℂ → ℂ} {z : ℂ} {S : Set ℂ}
    (ha : AnalyticOnNhd ℂ f S) (hc : IsPreconnected S) (hz : z ∈ S)
    (hits : ∃ᶠ w in 𝓝[≠] z, f w = 0) : ∀ w ∈ S, f w = 0 :=
  fun _ hw => ha.eqOn_zero_of_preconnected_of_frequently_eq_zero hc hz hits hw

theorem sinOnly {b : ℝ} (low : -1 < b) (high : b < 1)
    (hs : Real.sin (b * Real.pi) = 0) : b = 0 := by
  rcases lt_trichotomy b 0 with hn | he | hp
  · have u := Real.sin_pos_of_pos_of_lt_pi (x := -(b * Real.pi))
      (by nlinarith [Real.pi_pos]) (by nlinarith [Real.pi_pos])
    rw [Real.sin_neg, hs] at u
    linarith
  · exact he
  · have u := Real.sin_pos_of_pos_of_lt_pi (x := b * Real.pi)
      (mul_pos hp Real.pi_pos) (by nlinarith [Real.pi_pos])
    linarith

theorem atReturn (m b : ℝ) :
    momentum m b (Real.pi * I) = 0 ∧
    (energy m b (Real.pi * I)).im = -m * Real.sin (b * Real.pi) := by
  unfold momentum energy
  rw [exp_neg, exp_pi_mul_I, ← mul_assoc (b : ℂ), ← ofReal_mul]
  simp [exp_im]

theorem noRay {m b : ℝ} (hm : 0 < m) (low : -1 < b) (high : b < 1)
    {D : ℂ → ℂ → ℂ} (realRoots : RealRoots D) {S : Set ℂ} {z : ℂ}
    (ha : AnalyticOnNhd ℂ (fun w => D (energy m b w) (momentum m b w)) S)
    (hc : IsPreconnected S) (hz : z ∈ S) (hret : (Real.pi : ℂ) * I ∈ S)
    (hits : ∃ᶠ w in 𝓝[≠] z, D (energy m b w) (momentum m b w) = 0) :
    b = 0 := by
  have h := realRoots _ _ (propagate ha hc hz hits _ hret)
    (by rw [(atReturn m b).1]; rfl)
  rw [(atReturn m b).2] at h
  exact sinOnly low high ((mul_eq_zero.mp h).resolve_left (by linarith))

theorem companion {m : ℝ} {D : ℂ → ℂ → ℂ} {z : ℂ}
    (ha : AnalyticOnNhd ℂ (fun w => D (energy m 0 w) (momentum m 0 w)) Set.univ)
    (hits : ∃ᶠ w in 𝓝[≠] z, D (energy m 0 w) (momentum m 0 w) = 0)
    (w : ℂ) : D (-energy m 0 w) (momentum m 0 w) = 0 := by
  have h := propagate ha isPreconnected_univ (Set.mem_univ z) hits
    (-w + (Real.pi : ℂ) * I) (Set.mem_univ _)
  have e : energy m 0 (-w + Real.pi * I) = -energy m 0 w := by
    simp [energy, exp_add, exp_neg, exp_pi_mul_I]
    ring
  have p : momentum m 0 (-w + Real.pi * I) = momentum m 0 w := by
    simp [momentum, exp_add, exp_neg, exp_pi_mul_I]
    ring_nf
    exact Or.inl trivial
  rwa [e, p] at h

def endEnergy (c : ℝ) (z : ℂ) : ℂ := c * ((1 + exp (2*z))/2 - z)
def endMomentum (c : ℝ) (z : ℂ) : ℂ := c * ((1 - exp (2*z))/2 - z)
def point : ℂ := ⟨Real.log (3 * Real.pi / 2) / 2, 3 * Real.pi / 4⟩

theorem endImag : (exp (2 * point)).im = -(3 * Real.pi / 2) := by
  have hp := Real.pi_pos
  have hr : ((2:ℂ)*point).re = Real.log (3 * Real.pi / 2) := by
    simp [point]
    ring
  have hi : ((2:ℂ)*point).im = 2 * Real.pi - Real.pi / 2 := by
    simp [point]
    ring
  rw [exp_im,hr,hi,Real.exp_log (by linarith),Real.sin_two_pi_sub,Real.sin_pi_div_two]
  ring

theorem noEndpoint {c : ℝ} (hc : 0 < c)
    {D : ℂ → ℂ → ℂ} (realRoots : RealRoots D) {S : Set ℂ} {z : ℂ}
    (ha : AnalyticOnNhd ℂ (fun w => D (endEnergy c w) (endMomentum c w)) S)
    (hS : IsPreconnected S) (hz : z ∈ S) (hret : point ∈ S)
    (hits : ∃ᶠ w in 𝓝[≠] z, D (endEnergy c w) (endMomentum c w) = 0) : False := by
  have hp : (endMomentum c point).im = 0 := by
    simp [endMomentum, endImag, show point.im = 3 * Real.pi / 4 from rfl]
    ring_nf
    exact Or.inr trivial
  have h := realRoots _ _ (propagate ha hS hz hits _ hret) hp
  have he : (endEnergy c point).im = -c * (3 * Real.pi / 2) := by
    simp [endEnergy, endImag, show point.im = 3 * Real.pi / 4 from rfl]
    ring
  rw [he] at h
  nlinarith [Real.pi_pos]

def phase (τ : ℝ) (e : ℂ) := exp (-I * τ * e)

theorem unitPhase {τ : ℝ} (ht : 0 < τ) {e : ℂ} (hu : ‖phase τ e‖ = 1) :
    e.im = 0 := by
  rw [phase, norm_exp, Real.exp_eq_one_iff] at hu
  simp at hu
  exact (hu.resolve_left (by linarith))

theorem tick {τ : ℝ} (ht : 0 < τ)
    {D : ℂ → ℂ → ℂ}
    (unitary : ∀ l p, D l p = 0 → p.im = 0 → ‖l‖ = 1) :
    RealRoots (fun e p => D (phase τ e) p) :=
  fun _ _ h hp => unitPhase ht (unitary _ _ h hp)

end ReturnTest

#print axioms ReturnTest.propagate
#print axioms ReturnTest.sinOnly
#print axioms ReturnTest.atReturn
#print axioms ReturnTest.noRay
#print axioms ReturnTest.companion
#print axioms ReturnTest.endImag
#print axioms ReturnTest.noEndpoint
#print axioms ReturnTest.unitPhase
#print axioms ReturnTest.tick
