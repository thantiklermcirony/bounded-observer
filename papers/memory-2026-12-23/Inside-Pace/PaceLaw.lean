import SevenSwaps
noncomputable section
open Real WordClock Pace EchoGuard
open InsideKernel.Reconstruction (QuantumWeb)
namespace PaceLaw

variable {M : Type*} [Monoid M] [StarMul M] {n : ℕ} {f : M → ℂ} {Q : QuantumWeb M n}

/-- The clock and sign calibration remain explicit. The new operational
    premise refers to signals and preparation changes on repeated records. -/
def report (f : M → ℂ) (Q : QuantumWeb M n) : Prop :=
  WindowLaw.report f Q ∧
  ∀ (z : M) (p H : Fin n → ℝ), marked f Q z p →
    (∃ i j, p j < p i ∧ H i < H j) →
    (guarded p H ↔ QuietOdds.quiet p H) ∧
    (guarded p H → ∃ c d : ℝ, 0 < c ∧ (∀ i, H i = d - c*log (p i)) ∧
      WitnessLaw.tests f Q z p H c d ∧ WindowLaw.readings p H c ∧
      ∀ (w : Fin n → Fin n → ℝ), (∀ i j, 0 ≤ w i j) → ∀ t : ℝ,
        signal p H w t ≤ (1+2*(c*t)^2)*loss p w)

theorem extendReport (u : WindowLaw.report f Q) : report f Q := by
  refine ⟨u,?_⟩
  rintro z p H mark ⟨a,b,h,v⟩
  have i := oriented mark.2.1 h v
  refine ⟨i,fun slow => ?_⟩
  obtain ⟨c,d,r,law,tests,readings⟩ := u.2.2.2 z p H mark ⟨a,b,h,v⟩ (i.mp slow)
  exact ⟨c,d,r,law,tests,readings,fun _ hw t => uniform mark.2.1 hw law t⟩

theorem one (hf : InsideKernel.Reconstruction.Law f) :
    ∃ n, ∃ Q : QuantumWeb M n, report f Q := by
  obtain ⟨n,Q,w⟩ := WindowLaw.one hf
  exact ⟨n,Q,extendReport w⟩

end PaceLaw

#print axioms PaceLaw.extendReport
#print axioms PaceLaw.one
