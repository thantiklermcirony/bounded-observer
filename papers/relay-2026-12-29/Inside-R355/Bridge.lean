import Clock
import Threshold

/-! One calibrated comparison. The least-cost plan exists and all
    calibrated centered implementations agree as two subnormalized maps. -/
namespace Bridge355
open Clock355
noncomputable section
variable {V : Type*} [Fintype V] {N : ℕ}

def output {J : Type*} (p : Plan V) (n : ℕ) (level : J → ℕ) (rho : J → J → ℂ) :=
  (Threshold355.action level (Threshold355.cosGram p.w (fun i => (p.B i).t) n) rho,
   Threshold355.action level (Threshold355.sinGram p.w (fun i => (p.B i).t) n) rho)

theorem both {J : Type*} (p : Plan V) (hn : 0 < N) (g : calibrated p N)
    (level : J → ℕ) (valid : ∀ x, level x ≤ N) (rho : J → J → ℂ) :
    output p N level rho =
    (Threshold355.action level (Threshold355.shortBoth N) rho,
     Threshold355.action level (Threshold355.longBoth N) rho) := by
  have c : Threshold355.calibrated p.w (fun i => (p.B i).t) N :=
    for_threshold p hn g
  obtain ⟨a,b⟩ := Threshold355.identical p.w (fun i => (p.B i).t) N c hn level valid rho
  exact Prod.ext a b

theorem bridge (p : Plan V) (hn : 0 < N) (g : calibrated p N) :
    calibrated (optimal N hn) N ∧ Fintype.card (Fin N) ≤ Fintype.card V ∧
    cost (optimal N hn) ≤ cost p ∧
    (∃ i, ∀ j, ((optimal N hn).B j).t ≤ (p.B i).t) ∧
    ∀ {J : Type} (level : J → ℕ), (∀ x, level x ≤ N) → ∀ rho : J → J → ℂ,
      output p N level rho = output (optimal N hn) N level rho := by
  obtain ⟨a,b,c,d⟩ := simultaneous p hn g
  refine ⟨a,b,c,d,?_⟩
  intro J level valid rho
  exact (both p hn g level valid rho).trans (both (optimal N hn) hn a level valid rho).symm

end
end Bridge355
#print axioms Bridge355.both
#print axioms Bridge355.bridge
