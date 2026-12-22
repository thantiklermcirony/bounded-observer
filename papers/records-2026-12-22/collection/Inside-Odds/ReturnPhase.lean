import Envelope

noncomputable section
namespace ReturnPhase

open ClockFrame Real NodeAverage FitNodes

variable {n k : ℕ} {ι : Type*}

/-- A jump of one node changes the phase angle at step k by a full turn. -/
theorem common (hk : 0 < k) {t e b : ℝ} (h : t * (e-b) ∈ nodes k) :
    phase k t e = phase k t b * phase k 1 (node k ⟨0,hk⟩) := by
  obtain ⟨m, _, hm⟩ := Finset.mem_image.mp h
  have pos : (k:ℝ) ≠ 0 := by positivity
  have nr (j : Fin k) : (k:ℝ) * node k j = (2*(j.val:ℝ)+1-k)*π := by
    unfold node
    field_simp
  have u := nr m
  rw [hm] at u
  have v := nr ⟨0,hk⟩
  simp only [Nat.cast_zero] at v
  have step : (k:ℝ) * t * e = k * t * b + k * node k ⟨0,hk⟩ + 2*m.val*π := by
    linarith only [u,v]
  have step' := congrArg Complex.ofReal step
  unfold phase
  rw [← Complex.exp_add, Complex.exp_eq_exp_iff_exists_int]
  refine ⟨-(m.val:ℤ), ?_⟩
  push_cast at step' ⊢
  linear_combination (-Complex.I) * step'

/-- Each preparation returns as a ray. Its phase can depend on the preparation. -/
theorem cycle (hk : 0 < k) (p : Fin n → ℝ) (X : ι → Space n) (t : ℝ)
    (h : ∀ i j, 0 < weight X i j → t * energy p X i j ∈ nodes k) :
    ∀ i, ∃ z : ℂ, ‖z‖ = 1 ∧ roll (cost p) t X k i = z • X i := by
  intro i
  refine ⟨phase k t (average p X i) * phase k 1 (node k ⟨0,hk⟩), ?_, ?_⟩
  · rw [norm_mul, normPhase, normPhase, one_mul]
  · ext j
    change X i j * phase k t (cost p j) =
      (phase k t (average p X i) * phase k 1 (node k ⟨0,hk⟩)) * X i j
    by_cases z : X i j = 0
    · rw [z, zero_mul, mul_zero]
    · have pos : 0 < weight X i j := pow_pos (norm_pos_iff.mpr z) 2
      rw [common hk (h i j pos), mul_comm]

/-- Once equality localizes the energy support, any failed return
    excludes the minimum price. -/
theorem strict {p : Fin n → ℝ} {X : ι → Space n} {t D : ℝ} (hk : 0 < k)
    (low : LapPrice.price k t ≤ D)
    (support : LapPrice.price k t = D →
      ∀ i j, 0 < weight X i j → t * energy p X i j ∈ nodes k)
    (fails : ¬ ∀ i, ∃ z : ℂ, ‖z‖ = 1 ∧ roll (cost p) t X k i = z • X i) :
    LapPrice.price k t < D :=
  lt_of_le_of_ne low (fun e => fails (cycle hk p X t (support e)))

end ReturnPhase

#print axioms ReturnPhase.common
#print axioms ReturnPhase.cycle
#print axioms ReturnPhase.strict


