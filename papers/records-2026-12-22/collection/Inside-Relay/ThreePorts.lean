import ClosedOrbit
noncomputable section
open FiniteBill ClockFrame ReadingTime BlankCost Immediate MustMeet Writer
open scoped InnerProductSpace
namespace ThreePorts

variable {n h R F : ℕ} {ι Y : Type*} [Fintype ι] [Fintype Y]
  {X : ι → Space n} {q : ι → ℝ} {p : Fin n → ℝ} {t b W : ℝ}
  {y : Y} {f : ι → Y} {B : Ports ι Y (h*R) n}

/-- A matrix element for changing the clock and memory while leaving
    the source fixed. Values here are amplitudes of the generator. -/
def entry (B : Ports ι Y (h*R) n) (G : Space n → Space n)
    (a c : Fin (h*R)) (y z : Y) (i : ι) :=
  ⟪B (i,y,a),G (B (i,z,c))⟫_ℂ

theorem difference (room : Room p X q h R F t b W) (k : 1 < h*R)
    (sat : Grid p X (h*R) t)
    (a : runs p X t B (latch (h:=h) (R:=R) y f)) (i j : ι) (diff : f j ≠ f i) :
    let zero : Fin (h*R) := ⟨0,Nat.zero_lt_of_lt k⟩
    let one : Fin (h*R) := ⟨1,k⟩
    entry B (generator p) zero one y (f i) i ≠ 0 ∧
      entry B (generator p) zero one y (f i) j = 0 := by
  classical
  dsimp only [entry]
  constructor
  · rw [← initially a (Nat.zero_lt_of_lt k) i,← delivered a i 1 Nat.one_pos k]
    exact link room k sat i
  · rw [← initially a (Nat.zero_lt_of_lt k) j]
    apply ClosedOrbit.outside room sat j
    intro l
    rw [a j l,orthonormal_iff_ite.mp B.orthonormal]
    by_cases e : l = ⟨1,k⟩
    · subst l
      simp [latch,Ne.symm diff]
    · simp [Ne.symm e]

/-- A term missing one of the three ports has this property.
    It allows still more terms whose indicated entries cancel. -/
def blind (B : Ports ι Y (h*R) n) (G : Space n → Space n) :=
  ∀ a c : Fin (h*R), a ≠ c → ∀ u v : Y, u ≠ v →
    ∀ i j : ι, entry B G a c u v i = entry B G a c u v j

theorem necessary {α : Type*} [Fintype α] (room : Room p X q h R F t b W)
    (k : 1 < h*R) (a : runs p X t B (latch (h:=h) (R:=R) y f))
    (i j : ι) (change : y ≠ f i) (diff : f j ≠ f i)
    (L : α → Space n →ₗ[ℂ] Space n) (sum : ∀ v, generator p v = ∑ m, L m v)
    (each : ∀ m, blind B (L m)) :
    minimum (h*R) F t W < bill q (average p X) := by
  refine lt_of_le_of_ne (bound room) (fun sat => ?_)
  obtain ⟨live,dead⟩ := difference room k (contact room sat) a i j diff
  apply live
  refine Eq.trans ?_ dead
  unfold entry
  rw [sum,sum,inner_sum,inner_sum]
  refine Finset.sum_congr rfl fun m _ => ?_
  exact each m _ _ (by intro eq; have u := congrArg Fin.val eq; exact Nat.zero_ne_one u)
    y (f i) change i j

end ThreePorts

#print axioms ThreePorts.difference
#print axioms ThreePorts.necessary
