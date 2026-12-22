import Visible
import Stream
import Counter
import Ports
import Observables
noncomputable section
open Matrix Fresh InsideKernel.Reconstruction ObserverClosure Motion Return Ports

namespace Matter
variable {M : Type*} [Monoid M] [StarMul M] {W : M → ℂ}
    {n : ℕ} {Q : QuantumWeb M n}

theorem loop (hQ : ∀ g, (Q.act g).trace = W g)
    (g : M) (hu : star g * g = 1) :
    let a := unitReturn W g
    let t := score (omega n) (turn (Q.act g))
    t = Blind.test a (unitReturn W (g^2)) ∧
    (n = 2 → t ≤ 0 ∧ (t = 0 ↔ ‖a‖^2 = 1)) ∧
    (n = 3 → 0 ≤ t ∧ (t = 0 ↔ ‖a‖^2 = 1)) := by
  have un : (Q.act g)ᴴ * Q.act g = 1 := by
    rw [← Q.echo,← map_mul,hu,map_one]
  dsimp only [unitReturn]
  rw [dim_read Q hQ,← hQ,← hQ (g^2),map_pow,from_loop]
  refine ⟨rfl,?_,?_⟩
  · rintro rfl
    simpa using ObserverSpectrum.two _ un
  · rintro rfl
    simpa using ObserverSpectrum.three _ un


/-- A finite list of independent unitary trips must contain a decisive
return whenever the carrier has size two or three. -/
theorem decision (hQ : ∀ g, (Q.act g).trace = W g) (hn : 1 < n)
    (g : Pair n → M) (h : IsUnit (Matrix.of (fun i j => W (star (g i) * g j))))
    (u : ∀ i, star (g i) * g i = 1) :
    ∃ i, ‖unitReturn W (g i)‖^2 ≠ 1 ∧
      (n = 2 → score (omega n) (turn (Q.act (g i))) < 0) ∧
      (n = 3 → 0 < score (omega n) (turn (Q.act (g i)))) := by
  obtain ⟨i,loss⟩ := Visible.exists_loss hn hQ g h u
  obtain ⟨_,s,t⟩ := loop hQ (g i) (u i)
  refine ⟨i,loss,?_,?_⟩
  · intro e
    exact lt_of_le_of_ne (s e).1 (fun eq => loss ((s e).2.mp eq))
  · intro e
    exact lt_of_le_of_ne (t e).1 (fun eq => loss ((t e).2.mp eq.symm))

variable {Z X H K : Type*} [Fintype Z] [Fintype X] [Fintype H] [Fintype K]
    [DecidableEq H] [DecidableEq K]

def readings (n : ℕ) (Q : QuantumWeb M n) (g : Pair n → M) (Z X H K : Type*) [Fintype Z] [Fintype X]
    [Fintype H] [Fintype K] [DecidableEq H] [DecidableEq K] : Prop :=
  ∀ T : Hop n Z, faithful T → separate Q T g →
    n^2 ≤ Fintype.card Z ∧
    (∀ (P : Path T H K X) (z : ℂ),
      mass (done P z) = mass (envelope P z) ∧
      (yes P z)ᴴ * yes P z = ((n : ℂ)⁻¹ ^ 2) • ((done P z)ᴴ * done P z) ∧
      (0 < mass (done P z) → mass (yes P z) / mass (done P z) = 1/(n : ℝ)^2) ∧
      (1 < n → 0 < mass (done P z) →
        Observables.predict n (mass (yes P z) / mass (done P z)))) ∧
    (∀ (u v w c : ℂ), u*v-c^2 ≠ 0 → u*w-c^2 ≠ 0 →
      ∀ (A B : Matrix (Pair n) X ℂ)
        (left : Split (carry T A) u v w c) (right : Split (carry T B) u w v c),
      mass left.f.out * mass right.f.out =
        ((n : ℝ)^2-1)^2 * (mass left.y.out * mass right.y.out))

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E] [FiniteDimensional ℂ E]
/-- One count for records, reference pairs, field capacity and conditional colour tests. -/
theorem one_count (law : Law W) (nonzero : W 1 ≠ 0) :
    ∃ (n : ℕ) (Q : QuantumWeb M n), 0 < n ∧ W 1 = (n : ℂ) ∧
      (∀ g, (Q.act g).trace = W g) ∧
      SwapRead.check n Z X ∧
      (∀ B : Matrix (Fin n × Z) X ℂ, 0 < mass B →
        let p := mass (singlet (amplitude n) (SwapRead.join B)) / mass (SwapRead.join B)
        (∀ w : List Bool,
          let Y := Stream.walk true w (Reuse.put B)
          Yᴴ * Y = (↑(Stream.iid p w) : ℂ) • (Bᴴ * B)) ∧
        Counter.limit E p ∧ (1 < n → Observables.predict n p)) ∧
      (faithful (plain n (amplitude n)) ∧ localSymmetry Q (plain n (amplitude n))) ∧
      (∀ g : Pair n → M, IsUnit (Matrix.of (fun i j => W (star (g i) * g j))) →
        readings n Q g Z X H K ∧
        (1 < n → (∀ i, star (g i) * g i = 1) →
          ∃ i, ‖unitReturn W (g i)‖^2 ≠ 1 ∧
            (n = 2 → score (omega n) (turn (Q.act (g i))) < 0) ∧
            (n = 3 → 0 < score (omega n) (turn (Q.act (g i)))))) ∧
      (∀ g, star g * g = 1 →
        let a := unitReturn W g
        let t := score (omega n) (turn (Q.act g))
        t = Blind.test a (unitReturn W (g^2)) ∧
        (n = 2 → t ≤ 0 ∧ (t = 0 ↔ ‖a‖^2 = 1)) ∧
        (n = 3 → 0 ≤ t ∧ (t = 0 ↔ ‖a‖^2 = 1))) := by
  obtain ⟨n,Q,hn,en,hQ,m,h⟩ :=
    inside (Z := Z) (X := X) (H := H) (K := K) law nonzero
  refine ⟨n,Q,hn,en,hQ,SwapRead.independent hn,?_,m,?_,loop hQ⟩
  · intro B live
    have eq := (SwapRead.independent hn B).2.2 live
    refine ⟨?_,Counter.risk hn eq,fun big => Observables.shared (by exact_mod_cast big) eq⟩
    intro w
    rw [eq]
    exact Stream.stream hn B w
  intro g hg
  refine ⟨?_,fun big u => decision hQ big g hg u⟩
  intro T iT separateT
  have f : full W n := ⟨g,hg⟩
  have c := rotate hn hQ g hg separateT
  obtain ⟨card,eq⟩ := h f T iT c
  have row := unique_rows hn (spans hn hQ f) iT c
  refine ⟨card,?_,fun _ _ _ _ hv hw => cancel hn iT row hv hw⟩
  intro P z
  obtain ⟨e,r,_,q⟩ := eq P z
  refine ⟨e,r,q,?_⟩
  intro big live
  exact Observables.shared (by exact_mod_cast big) (q live)

end Matter

#print axioms Matter.loop
#print axioms Matter.decision
#print axioms Matter.one_count
