import ThirdTick
noncomputable section
open Matrix Real VisibleGap TwoSlopes LocalEcho WindowRead WordClock
open InsideKernel.Reconstruction (QuantumWeb)
namespace WindowLaw

variable {M : Type*} [Monoid M] [StarMul M] {n : ℕ} {f : M → ℂ} {Q : QuantumWeb M n}

def readings (p H : Fin n → ℝ) (c : ℝ) : Prop :=
  ∀ (Y : Mat n), Y ≠ 0 →
    HasDerivAt (pairedEcho p H Y) (sumRate p Y c) 0 ∧
    0 ≤ sumRate p Y c ∧
    (sumRate p Y c = 0 ↔ pureGap p Y) ∧
    ∀ h : ℝ, 0 < h → safe H h →
      0 ≤ score p H Y h ∧ (score p H Y h = 0 ↔ pureGap p Y) ∧
      (score p H Y h = 0 → ∀ t, evolve H t Y = Complex.exp
        (↑(c*(log (LocalEcho.start p H Y 0).re - log (LocalEcho.back p H Y 0).re)*t)
          * Complex.I) • Y) ∧
      (∀ t, error (F p Y) (Z p) (ratio p Y) (c*t) +
        error (R p Y) (-Z p) (-ratio p Y) (c*t) ≤
        PhaseBudget.factor (c*t) * (π * score p H Y h / (2*h*c))) ∧
      (∀ a b : Mat n →ₗ[ℂ] ℂ, a Y = b Y → (∃ t, a (evolve H t Y) ≠ b (evolve H t Y)) →
        0 < score p H Y h)

theorem visible {p H : Fin n → ℝ} {c d : ℝ} (a : ∀ i, 0 < p i)
    (v : 0 < c) (law : ∀ i, H i = d - c*log (p i)) : readings p H c := by
  intro Y y
  obtain ⟨s,g,_⟩ := VisibleGap.test a y v
  refine ⟨LocalEcho.derivative law Y,s,g,?_⟩
  intro h u r
  obtain ⟨x,z⟩ := WindowRead.check a v law y u r
  exact ⟨x,z,OutsideWrite.zeroPredicts a v law y u r,OutsideWrite.bounded a v law y u r,
    OutsideWrite.writes a v law y u r⟩

open ExchangeCut LocalSwap
def localTest : Prop :=
  ∀ (A B : Type) [Fintype A] [Fintype B] [DecidableEq A] [DecidableEq B]
    (Z W : Sq (A × B)) (V : ℝ → Sq (A × B)), Z * W = 1 → (Z * Zᴴ).trace = 1 →
    TwoWaits.Motion V → ∀ a b : ℝ, Irrational (a/b) →
    ((singleCopy (Z*Zᴴ) (V a)).re = 1 ∧ (singleCopy (Z*Zᴴ) (V b)).re = 1 ↔
       ∀ t, ExchangeCut.split (V t))

def portTest : Prop :=
  ‖ThirdTick.amplitude (1/3)‖^2 = 3/16 ∧
  ∀ (V : Sq PortLimit.Three) (u : PortLimit.Three → ℝ),
    V ∈ unitaryGroup PortLimit.Three ℂ → (∀ i, |u i| ≤ 1) →
    ∀ (J : Type) [Fintype J] (L : J → Sq PortLimit.Three),
      PortLimit.H V u = ∑ j, L j → (∀ j, PortLimit.misses (L j)) →
        1/8 ≤ ‖ThirdTick.amplitude (1/3)‖^2 -
          ‖PortLimit.run V u (π/6) PortLimit.target PortLimit.input‖^2

theorem general : localTest ∧ portTest := by
  constructor
  · intro A B _ _ _ _ Z W V i o m a b irr
    exact TwoWaits.two m i o irr
  · refine ⟨ThirdTick.prediction,?_⟩
    intro V u v r J _ L sum small
    exact ThirdTick.separation v r L sum small

/-- The first two experiments are independent finite matrix facts.
    The last clause uses the particular reconstructed representation. -/
def report (f : M → ℂ) (Q : QuantumWeb M n) : Prop :=
  WitnessLaw.report f Q ∧ localTest ∧ portTest ∧
  ∀ (z : M) (p H : Fin n → ℝ), marked f Q z p →
    (∃ i j, p j < p i ∧ H i < H j) → QuietOdds.quiet p H →
    ∃ c d : ℝ, 0 < c ∧ (∀ i, H i = d - c*log (p i)) ∧
      WitnessLaw.tests f Q z p H c d ∧ readings p H c

theorem summary (r : WitnessLaw.report f Q) : report f Q := by
  refine ⟨r,general.1,general.2,?_⟩
  intro z p H m gap quiet
  obtain ⟨c,d,h,law,tests⟩ := r.2 z p H m gap quiet
  exact ⟨c,d,h,law,tests,visible m.2.1 h law⟩

theorem one (hf : InsideKernel.Reconstruction.Law f) :
    ∃ n, ∃ Q : QuantumWeb M n, report f Q := by
  obtain ⟨n,Q,r⟩ := WitnessLaw.one hf
  exact ⟨n,Q,summary r⟩

end WindowLaw

#print axioms WindowLaw.visible
#print axioms WindowLaw.general
#print axioms WindowLaw.summary
#print axioms WindowLaw.one
