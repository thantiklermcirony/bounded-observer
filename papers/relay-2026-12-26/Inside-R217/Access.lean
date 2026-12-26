import Relay
import Mathlib.Tactic.NormNum

namespace Access217
noncomputable section
open Relay217

-- S and R are squared separations in the slow and interior components,
-- divided by one common positive constant. A and V are fixed allowances.
structure Trial where
  t : ℝ
  energy : ℝ
  slow : ℝ
  fast : ℝ

def uniformRead {U : Type} (plans : U → Trial → Prop) : Prop :=
  ∃ e : ℝ, 0 < e ∧ ∀ b : U, ∃ z, plans b z ∧ e ≤ z.slow ∧ e ≤ z.fast

def edge {U : Type} (plans : U → Trial → Prop) (A V : ℝ) (n : ℕ) : Prop :=
  ∀ K : ℝ, 1 ≤ K → ∃ (b : U) (h : ℝ), 0 ≤ h ∧ h*K^(n+5) ≤ 1 ∧
    ∀ z, plans b z →
      0 ≤ z.energy ∧ z.t*z.energy ≤ A ∧ z.slow ≤ h*z.t ∧
      (K^(n+3) ≤ z.t →
        z.fast ≤ (1+V)/K^2 + z.energy*K^(n+1)+K^n/z.t^2)

theorem finite_test {U : Type} {plans : U → Trial → Prop} {A V : ℝ} {n : ℕ}
    (ha : 0 ≤ A) (hv : 0 ≤ V) (law : edge plans A V n)
    (K : ℝ) (hk : 1 ≤ K) :
    ∃ b, ∀ z, plans b z →
      z.slow*K^2 ≤ 2+V+A ∨ z.fast*K^2 ≤ 2+V+A := by
  obtain ⟨b,h,hh,mar,hb⟩ := law K hk
  refine ⟨b,?_⟩
  intro z hz
  obtain ⟨hf,cap,hs,hr⟩ := hb z hz
  exact both hk hh hv hf ha mar cap hs hr

theorem calibration {e C : ℝ} (he : 0 < e) (hc : 0 ≤ C) :
    ∃ K : ℝ, 1 ≤ K ∧ C < e*K^2 := by
  let K := 1+C/e
  have hk : 1 ≤ K := le_add_of_nonneg_right (div_nonneg hc he.le)
  have h : C < K*e := by
    dsimp [K]
    rw [add_mul,div_mul_cancel₀ _ he.ne']
    linarith
  have h₂ := mul_le_mul_of_nonneg_left (show K ≤ K^2 by nlinarith) he.le
  exact ⟨K,hk,by linarith only [h,h₂]⟩

theorem lost {U : Type} {plans : U → Trial → Prop} {A V : ℝ} {n : ℕ}
    (ha : 0 ≤ A) (hv : 0 ≤ V) (law : edge plans A V n) :
    ¬ uniformRead plans := by
  rintro ⟨e,he,h⟩
  obtain ⟨K,hk,hlarge⟩ := calibration he (show 0 ≤ 2+V+A by linarith)
  obtain ⟨b,hb⟩ := finite_test ha hv law K hk
  obtain ⟨z,hz,hs,hf⟩ := h b
  rcases hb z hz with a|a
  · exact (not_lt_of_ge ((mul_le_mul_of_nonneg_right hs (sq_nonneg K)).trans a)) hlarge
  · exact (not_lt_of_ge ((mul_le_mul_of_nonneg_right hf (sq_nonneg K)).trans a)) hlarge

-- The construction may choose the finite budgets. Exclusion must work for all of them.
theorem common_iff {U : Type} {B : Type} (same : Prop)
    (plans : B → U → Trial → Prop)
    (construct : same → ∃ j, uniformRead (plans j))
    (exposed : ¬ same → ∀ j, ∃ A V n, 0 ≤ A ∧ 0 ≤ V ∧ edge (plans j) A V n) :
    same ↔ ∃ j, uniformRead (plans j) := by
  refine ⟨construct,?_⟩
  rintro ⟨j,hj⟩
  by_contra h
  obtain ⟨A,V,n,ha,hv,law⟩ := exposed h j
  exact lost ha hv law hj


end
end Access217

#print axioms Access217.finite_test
#print axioms Access217.calibration
#print axioms Access217.lost
#print axioms Access217.common_iff
