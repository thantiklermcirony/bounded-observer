import NoiseFloor
noncomputable section
open Matrix Real LoopMap WordClock ClockFrame WeightTest ClockRisk EchoMean
open InsideKernel.Reconstruction (QuantumWeb)
namespace WitnessLaw

variable {M : Type*} [Monoid M] [StarMul M] {n : ℕ} {f : M → ℂ} {Q : QuantumWeb M n}

/-- The scale and energy offset must work for all trials of this same clock. -/
def tests (f : M → ℂ) (Q : QuantumWeb M n) (z : M) (p H : Fin n → ℝ) (c d : ℝ) :=
  ∀ (q : Fin n → ℝ) (U : Mat n), (∀ j, 0 < q j) → (∑ j, q j = 1) →
    U ∈ unitaryGroup (Fin n) ℂ →
    ∀ (ι : Type) [Fintype ι] (x : ι → M) (b : ℝ) (a : ι → ℝ),
    (available Q q U x b a →
      0 ≤ SquareRead.score f z q x b a ∧
      (SquareRead.score f z q x b a = 0 ↔ agrees p q U) ∧
      (SquareRead.score f z q x b a = 0 → ∀ t, U * step H t = trial q U c d t) ∧
      ∀ t, risk p H q U c d t ^ 2 ≤
         NoiseFloor.gain (c*t)^2 * (n * SquareRead.score f z q x b a)) ∧
    (available Q (cost q) U x b a →
      0 ≤ meter f z x b a - entropy p ∧
      (meter f z x b a - entropy p = 0 ↔ agrees p q U) ∧
      ∀ t, risk p H q U c d t ≤
        PhaseBudget.factor (c*t) * (meter f z x b a - entropy p))

theorem certify (s : Shows f Q) {z : M} {p H : Fin n → ℝ} {c d : ℝ}
    (m : marked f Q z p) (law : ∀ i, H i = d - c*log (p i)) :
    tests f Q z p H c d := by
  intro q U v r u ι _ x b a
  have pos := m.2.1
  have sum := WordClock.normal s m
  constructor
  · intro h
    rw [SquareRead.identity s m u h]
    have e := SquareRead.equivalent (U:=U) pos v
    exact ⟨SquareRead.nonneg _ _ _,e.trans (exactTest pos),
      fun y => predicts pos law (e.mp y),NoiseFloor.stableSquare pos v sum r u law⟩
  · intro h
    have k : meter f z x b a = cross p q U := EchoMean.expected s m h
    rw [k,WeightTest.expand pos v sum r u]
    exact ⟨WeightTest.nonneg pos _ _,exactTest pos,ClockRisk.stable pos law⟩

def report (f : M → ℂ) (Q : QuantumWeb M n) : Prop :=
  RelayLaw.report f Q ∧
  ∀ (z : M) (p H : Fin n → ℝ), marked f Q z p →
    (∃ i j, p j < p i ∧ H i < H j) → QuietOdds.quiet p H →
    ∃ c d : ℝ, 0 < c ∧ (∀ i, H i = d - c*log (p i)) ∧
      tests f Q z p H c d

theorem summary (r : RelayLaw.report f Q) : report f Q := by
  refine ⟨r,?_⟩
  intro z p H m gap quiet
  obtain ⟨c,d,h,law,_⟩ := r.2.2 z p H m gap quiet
  exact ⟨c,d,h,law,certify r.1.1.1 m law⟩

theorem one (hf : InsideKernel.Reconstruction.Law f) :
    ∃ n, ∃ Q : QuantumWeb M n, report f Q := by
  obtain ⟨n,Q,r⟩ := RelayLaw.one hf
  exact ⟨n,Q,summary r⟩

end WitnessLaw

#print axioms WitnessLaw.certify
#print axioms WitnessLaw.summary
#print axioms WitnessLaw.one
