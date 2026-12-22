import StoreTime
noncomputable section
open Real FirstPair Pace WordClock
open InsideKernel.Reconstruction (QuantumWeb)
namespace StoreGate

variable {ι : Type*} {p E : ι → ℝ} {r : ℝ}

/-- A uniform bit can compensate either sign of an energy gap. Only
    half of each word pair is exchanged. Its gap is supplied by the device. -/
def test (p E : ι → ℝ) (r : ℝ) : Prop :=
  ∃ δ τ : ℝ, 0 < δ ∧ 0 < τ ∧ ∀ (i j a b : ι) (k l : ℤ) (N : ℕ) (t : ℝ),
    0 < t → t ≤ τ →
    disturb (mass p i j a b k l) N (gap (fun x => log (p x)) i j a b k l) / 2 ≤ δ →
    alarm (mass p i j a b k l) N (gap E i j a b k l) (|1-r| * t) / 2 ≤ 1/4

theorem blind (p E : ι → ℝ) : test p E 1 := by
  refine ⟨1,1,one_pos,one_pos,?_⟩
  intro i j a b k l n t _ _ _
  norm_num [alarm]

theorem transfer (u : r ≠ 1) : test p E r ↔ guarded p E := by
  have h : 0 < |1-r| := abs_pos.mpr (sub_ne_zero.mpr (Ne.symm u))
  constructor
  · rintro ⟨δ,τ,d,z,g⟩
    refine ⟨2*δ,|1-r| * τ,by positivity,by positivity,?_⟩
    intro i j a b k l n t x y v
    have f := g i j a b k l n (t/|1-r|) (div_pos x h)
      ((div_le_iff₀ h).mpr (by linarith)) (by linarith)
    rw [mul_div_cancel₀ _ h.ne'] at f
    linarith
  · rintro ⟨δ,τ,d,z,g⟩
    refine ⟨δ/2,τ/|1-r|,by positivity,by positivity,?_⟩
    intro i j a b k l n t x y v
    have f := g i j a b k l n (|1-r| * t) (mul_pos h x)
      (by linarith [(le_div_iff₀ h).mp y]) (by linarith)
    linarith

theorem select (hp : ∀ i, 0 < p i) {a b : ι} (s : p b < p a) (u : r ≠ 1) :
    test p E r ↔ ∃ c d : ℝ, ∀ i, E i = d - c*log (p i) := by
  rw [transfer u, Pace.select hp s]

variable {M : Type*} [Monoid M] [StarMul M] {n : ℕ} {f : M → ℂ}

/-- The joint energy control and clock detuning must be justified physically. -/
theorem one (hf : InsideKernel.Reconstruction.Law f) :
    ∃ n, ∃ Q : QuantumWeb M n, PaceLaw.report f Q ∧
    ∀ (z : M) (p H : Fin n → ℝ), marked f Q z p →
      (∃ i j, p j < p i ∧ H i < H j) →
      test p H 1 ∧ ∀ r : ℝ, r ≠ 1 → (test p H r ↔ QuietOdds.quiet p H) := by
  obtain ⟨k,Q,w⟩ := PaceLaw.one hf
  refine ⟨k,Q,w,?_⟩
  intro z p H mark sign
  exact ⟨blind _ _, fun _ u => (transfer u).trans (w.2 z p H mark sign).1⟩

end StoreGate

#print axioms StoreGate.blind
#print axioms StoreGate.transfer
#print axioms StoreGate.select
#print axioms StoreGate.one
