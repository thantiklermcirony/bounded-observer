import Loop
import Average
import Mathlib.Tactic.LinearCombination

open Filter Topology
namespace Joint
noncomputable section

-- K and V are squared momentum and speed. P is their unsquared pairing.
theorem support {B K V P gamma m : ℝ}
    (eb : 0 < B) (gg : 0 < gamma) (mm : 0 < m)
    (unit : gamma^2*(1-V) = 1)
    (first : 2*(B*P-K) = 0) (second : 2*(B*V-P) = 0)
    (mass : B^2-K = m^2) : gamma*(B-P) = m := by
  have ep : P = B*V := by linarith
  have ek : K = B*P := by linarith
  have t : gamma^2*(B-P) = B := by
    rw [ep]
    linear_combination B * unit
  have pos : 0 < gamma*(B-P) := by
    have h : gamma*(gamma*(B-P)) = B := by rw [← mul_assoc, ← sq, t]
    exact pos_of_mul_pos_right (h.symm ▸ eb) gg.le
  have sqr : (gamma*(B-P))^2 = m^2 := by
    rw [mul_pow, sq (B-P), ← mul_assoc, t]
    rw [ek] at mass
    linarith
  nlinarith

variable {R : Type} [NormedRing R] [NormedAlgebra ℂ R]
variable {X : Type} [NormedAddCommGroup X] [NormedSpace ℝ X]
variable {U : Set X} {g : X → ℝ} {S : Set ℝ}

theorem select {ι : Type} [Fintype ι] {C A L m : ℝ}
    {w d t b : ι → ℝ}
    (ho : IsOpen U) (hc : IsPreconnected U)
    (dg : DifferentiableOn ℝ g U) (hd : ContinuousOn (fderiv ℝ g) U)
    (dense : Dense S) (chart : X → Loop.Chart R)
    (dynamics : ∀ p ∈ U, fderiv ℝ g p ≠ 0 → Loop.Branch (chart p))
    (spectrum : ∀ p ∈ U, fderiv ℝ g p ≠ 0 → g p ∈ S → Loop.Compatible (chart p))
    (q : X) (hq : q ∈ U) (value : g q = m^2) (mm : 0 < m)
    (B K V P gamma : X → ℝ) (velocity : X → X)
    (defect : ∀ p ∈ U, g p = (B p)^2-K p)
    (pos : ∀ p ∈ U, 0 < B p ∧ 0 < gamma p)
    (unit : ∀ p ∈ U, (gamma p)^2*(1-V p) = 1)
    (first : ∀ p ∈ U, 2*(B p*P p-K p) = fderiv ℝ g p p)
    (second : ∀ p ∈ U, 2*(B p*V p-P p) = fderiv ℝ g p (velocity p))
    (avg : ℕ → (X → ℝ) → ℝ)
    (const : ∀ r : ℕ, r ≤ 3 → ∀ f : X → ℝ, (∀ p ∈ U, f p = m) → avg r f = m)
    (mom : Average.Moments C A (fun r => avg r (fun p => gamma p*(B p-P p))) w d t)
    (hw : ∀ i, 0 < w i) (hl : 0 < L) (hd2 : ∀ i, 2*L ≤ d i)
    (ht : ∀ i, L^2*(b i)^2 ≤ (t i-1)^2) (nonneg : 0 ≤ C) :
    (∀ p ∈ U, (B p)^2 = m^2 + K p) ∧ (∀ i, b i = 0) := by
  have flat {x y : X} (hx : x ∈ U) (hy : y ∈ U) := Loop.boundary ho hc dg hd dense chart dynamics spectrum hx hy
  have same (p : X) (hp : p ∈ U) : (B p)^2-K p = m^2 :=
    (defect p hp).symm.trans ((flat hp hq).trans value)
  refine ⟨fun p hp => sub_eq_iff_eq_add.mp (same p hp),?_⟩
  apply Average.vanish (M := m) (O := 0) mom hw hl hd2 ht nonneg
  intro r hr
  rw [zero_mul, add_zero]
  apply const r hr
  intro p hp
  have e : g =ᶠ[𝓝 p] fun _ => g q := by
    filter_upwards [ho.eventually_mem hp] with x hx
    exact flat hx hq
  have de : fderiv ℝ g p = 0 := e.fderiv_eq.trans (fderiv_const_apply _)
  have d1 := first p hp
  have d2 := second p hp
  rw [de] at d1 d2
  exact support (pos p hp).1 (pos p hp).2 mm (unit p hp) d1 d2 (same p hp)
end
end Joint

#print axioms Joint.support
#print axioms Joint.select
